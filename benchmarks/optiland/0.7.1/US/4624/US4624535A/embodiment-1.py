"""US4624535A/embodiment-1: microscope objective, 7 elements, 1 mm, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 0.8

ROWS = [  # radius, thickness, index
    (-0.726, 0.618, 1.6968),  # 1
    (-12.571, 0.429, 1.697),
    (-1.328, 1.012, None),
    (-10.464, 0.531, 1.48749),
    (-1.658, 0.058, None),  # 5
    (3.38, 0.515, 1.497),
    (-1.282, 0.322, 1.80518),
    (359.613, 0.509, None),
    (1.378, 0.392, 1.5927),
    (-37.389, 0.142, None),  # 10
    (0.998, 0.667, 1.61405),
    (0.569, 0.521, None),
    (INF, 0.022, 1.523),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4624535A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
print(json.dumps(out))
