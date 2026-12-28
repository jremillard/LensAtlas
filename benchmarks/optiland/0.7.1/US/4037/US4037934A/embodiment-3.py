"""US4037934A/embodiment-3: microscope objective, 7 elements, 1 mm, NA 0.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.9

ROWS = [  # radius, thickness, index
    (-21.664, 0.759, 1.486),  # 1
    (-1.253, 0.173, 1.618),
    (-6.84, 0.518, None),
    (5.536, 0.38, 1.618),
    (-71.639, 0.069, None),  # 5
    (1.303, 1.07, 1.4339),
    (-1.723, 0.138, 1.74),
    (11.338, 0.155, None),
    (1.219, 0.414, 1.487),
    (10.335, 0.017, None),  # 10
    (0.604, 0.587, 1.774),
    (0.819, 0.094, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4037934A/embodiment-3")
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
