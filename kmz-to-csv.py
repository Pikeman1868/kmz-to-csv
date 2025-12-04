import sys
import os
import argparse
from pathlib import Path
from typing import List
from logging import basicConfig, info, INFO, error
import zipfile
import tempfile
import fiona
import geopandas as gpd
import pandas as pd
from fastkml import kml

SUCCESS = 0
ERROR = 1



def main(args: List[str] = sys.argv[1:]) -> int:
    
    results = SUCCESS
    fiona.supported_drivers['KML'] = 'rw'
    namespace = parse_args(args)
    
    kmz_file_path = namespace.filename
    info(f"input file: {kmz_file_path}")
    outputdir = Path(os.getcwd())
    info(f"output: {outputdir}")
    
    try :
        with zipfile.ZipFile(kmz_file_path, 'r') as kmz:
            with tempfile.TemporaryDirectory() as temp_dir:
                temp = Path(temp_dir)
                kmz.extractall(temp)

                for entry in temp.iterdir() :
                    if entry.match('*.kml'):
                        k = kml.KML.parse(entry) 
                        for i in k.features:
                            info(i)
    except Exception as e:
        error(e)
        results = ERROR


    return results


def parse_args(args: List[str]) -> argparse.Namespace:
    arguments = argparse.ArgumentParser(prog="KMZ-To-CSV")
    arguments.add_argument('filename', type=Path)
    return arguments.parse_args(args)




if __name__ == "__main__":
    basicConfig(level=INFO)
    sys.exit(main(sys.argv[1:]))