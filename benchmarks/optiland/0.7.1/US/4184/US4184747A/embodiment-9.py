"""US4184747A/embodiment-9: microscope objective, 8 elements, 1 mm, NA 0.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.4

ROWS = [  # radius, thickness, index
    (-1.2355, 0.1869, 1.6223),  # 1
    (5.1341, 0.746, 1.72),
    (-1.9156, 4.0225, None),
    (3.5288, 0.6913, 1.4925),
    (-2.1463, 0.2459, 1.80741),  # 5
    (-288.1485, 0.0349, None),
    (2.388, 0.8657, 1.4925),
    (-1.7989, 0.3109, 1.58406),
    (-12.4704, 0.0024, None),
    (1.3593, 0.4225, 1.4925),  # 10
    (6.6031, 0.0239, None),
    (0.9896, 0.9919, 1.8061),
    (0.542, 0.1608, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4184747A/embodiment-9")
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
