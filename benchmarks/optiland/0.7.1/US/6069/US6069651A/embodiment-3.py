"""Eyepiece of an endoscope with a focusing lens and the lens of a TV camera, magnification 1.936. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.27  # no value depends on it
DISTANCE = 4.89  # of the object

ROWS = [  # radius, thickness, index
    (6.3973, 0.2709, 1.78472),  # 1
    (2.4609, 0.7827, 1.66672),
    (-5.6582, 1.0205, None),
    (INF, 0.9031, 1.7682),
    (INF, 0.9633, None),  # 5
    (5.6839, 0.4515, 1.7682),
    (33.9537, 0.6044, None),
    (INF, 1.5052, 1.7682),
    (INF, 0.1505, None),
    (INF, 0.5208, None),  # 10
    (1.5457, 0.5713, 1.56873),
    (2.3295, 0.7455, None),
    (-3.1395, 0.5986, 1.80518),
    (1.6625, 0.8894, None),
    (6.0283, 0.587, 1.801),  # 15
    (-3.5327, 4.402607, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6069651A/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["f_adapter"] = None  # this program cannot calculate it
out["f_focusing"] = None  # this program cannot calculate it
out["f_camera"] = None  # this program cannot calculate it
print(json.dumps(out))
