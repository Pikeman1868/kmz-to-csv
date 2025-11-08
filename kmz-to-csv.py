import sys
import os
import argparse
from pathlib import Path
from typing import List
from logging import basicConfig, info, INFO
import zipfile
import tempfile
import fiona
import geopandas as gpd
import pandas as pd

SUCCESS = 0
ERROR = 1



def main(args: List[str] = sys.argv[1:]) -> int:
    
    fiona.supported_drivers['KML'] = 'rw'
    namespace = parse_args(args)
    
    kmz_file_path = namespace.filename
    info(f"input file: {kmz_file_path}")
    outputdir = Path(os.getcwd())
    info(f"output: {outputdir}")
    
    
    with zipfile.ZipFile(kmz_file_path, 'r') as kmz:
        with tempfile.TemporaryDirectory() as temp_dir:
            temp = Path(temp_dir)
            kmz.extractall(temp)

            for entry in temp.iterdir() :
                if entry.match('*.kml'):
                    gdf_list = []
                    for layer in fiona.listlayers(entry):
                        layer_gdf = gpd.read_file(entry, driver='KML', layer=layer)
                        gdf_list.append(layer_gdf)
                    full_gdf = gpd.GeoDataFrame(pd.concat(gdf_list, ignore_index=True))
                    full_gdf.to_csv(outputdir / "output.csv")


    return SUCCESS


def parse_args(args: List[str]) -> argparse.Namespace:
    arguments = argparse.ArgumentParser(prog="KMZ-To-CSV")
    arguments.add_argument('filename', type=Path)
    return arguments.parse_args(args)




if __name__ == "__main__":
    basicConfig(level=INFO)
    sys.exit(main(sys.argv[1:]))