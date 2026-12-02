import os
import sys

DOSSIER_APP = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DOSSIER_APP)

from app import app as application
