"""US5532879A/embodiment-3: microscope system, 9 elements, 1.6 mm, NA 0.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 0.416

ROWS = [  # radius, thickness, index
    (-0.622, 0.05, 1.61266),  # 1
    (INF, 0.1, 1.66755),
    (-0.982, 0.16, None),
    (-6.97, 0.04, 1.7495),
    (1.742, 0.13, 1.6172),  # 5
    (-1.03, 2.0, None),
    (0.746, 0.05, 1.72),
    (-5.997, 0.004, None),
    (0.243, 0.1, 1.60311),
    (INF, 0.06, 1.60342),  # 10
    (0.268, 0.03, None),
    (0.84, 0.03, 1.68893),
    (0.157, 0.46, None),
    (0.871, 0.05, 1.56384),
    (-0.46, 0.4, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5532879A/embodiment-3")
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
