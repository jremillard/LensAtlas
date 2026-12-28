"""US4280757A/embodiment-3: microscope objective, 8 elements, 1 mm, NA 0.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.3

ROWS = [  # radius, thickness, index
    (-4.8303, 0.2073, 1.49782),  # 1
    (0.9838, 0.6243, 1.43389),
    (-0.9655, 0.2098, 1.6425),
    (-1.9644, 2.0602, None),
    (3.0137, 0.462, 1.497),  # 5
    (-6.3585, 0.0262, None),
    (1.7094, 0.6243, 1.43389),
    (-2.5147, 0.1748, 1.64769),
    (-3.7964, 0.0125, None),
    (0.7219, 0.6493, 1.43389),  # 10
    (-1.8749, 0.3121, 1.64769),
    (0.9636, 0.1324, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4280757A/embodiment-3")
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
