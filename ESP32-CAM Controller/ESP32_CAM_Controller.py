from calendar import c
from re import DEBUG, L
import sys
from turtle import clear
import pandas as pd
import matplotlib.pyplot as plt
import os
import time
import subprocess
import numpy as np
import math
import pyvisa
import msvcrt
import shutil
from enum import Enum

nothing = " "

def LinePrint():
    columns, rows = shutil.get_terminal_size()
    print("-" * columns)

