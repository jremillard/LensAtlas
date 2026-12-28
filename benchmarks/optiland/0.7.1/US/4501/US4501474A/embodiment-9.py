"""US4501474A/embodiment-9: microscope objective, 8 elements, 0.837 mm, NA 0.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 0.11718

ROWS = [  # radius, thickness, index
    (0.1211, 0.063, 1.497),  # 1
    (-0.1116, 0.014, 1.50048),
    (2.1564, 0.0023, None),
    (0.0943, 0.0116, 1.74),
    (0.0524, 0.0453, 1.497),  # 5
    (0.0834, 0.0211, None),
    (-0.0862, 0.0116, 1.60311),
    (0.0561, 0.0479, 1.5927),
    (-0.1454, 0.0571, None),
    (0.1877, 0.012, 1.6968),  # 10
    (0.0783, 0.1791, None),
    (-0.4311, 0.0327, 1.755),
    (-0.1438, 0.06008, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4501474A/embodiment-9")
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
