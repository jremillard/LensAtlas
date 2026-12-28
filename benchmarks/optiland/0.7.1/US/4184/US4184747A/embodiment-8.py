"""US4184747A/embodiment-8: microscope objective, 8 elements, 1 mm, NA 0.7. Optiland 0.7.1.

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
    (-1.2292, 0.2144, 1.6223),  # 1
    (5.0874, 0.6848, 1.72),
    (-1.8949, 3.9211, None),
    (3.5089, 0.7117, 1.4925),
    (-2.1129, 0.224, 1.80741),  # 5
    (INF, 0.0348, None),
    (2.4077, 0.9142, 1.4925),
    (-1.7424, 0.275, 1.58406),
    (-11.8263, 0.0238, None),
    (1.37, 0.3722, 1.4925),  # 10
    (7.838, 0.0238, None),
    (0.9964, 1.0112, 1.8061),
    (0.5413, 0.1604, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4184747A/embodiment-8")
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
