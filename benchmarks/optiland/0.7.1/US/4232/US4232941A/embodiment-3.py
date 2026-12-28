"""US4232941A/embodiment-3: microscope objective, 10 elements, 1 mm, NA 0.4. Optiland 0.7.1.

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
    (1.6404, 0.0934, 1.6134),  # 1
    (0.7013, 0.2818, 1.43389),
    (-0.9256, 0.1942, 1.6134),
    (-3.4302, 0.0048, None),
    (0.5082, 0.1251, 1.6393),  # 5
    (2.9619, 0.052, None),
    (0.3457, 0.1101, 1.497),
    (-2.9619, 0.1619, 1.6134),
    (0.1766, 0.2453, None),
    (-0.1871, 0.1755, 1.74),  # 10
    (0.8253, 0.1176, 1.43389),
    (-0.2822, 0.0048, None),
    (0.624, 0.0703, 1.497),
    (-0.558, 0.0048, None),
    (0.3149, 0.2882, 1.78472),  # 15
    (0.3679, 0.0988, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4232941A/embodiment-3")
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
