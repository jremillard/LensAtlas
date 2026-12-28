"""US4624535A/embodiment-2: microscope objective, 7 elements, 1 mm, NA 0.4. Optiland 0.7.1.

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
    (-0.681, 1.095, 1.7495),  # 1
    (-1.242, 0.9, None),
    (25.58, 0.363, 1.497),
    (-2.442, 0.16, None),
    (3.486, 0.509, 1.497),  # 5
    (-1.454, 0.326, 1.74),
    (13.374, 0.411, None),
    (1.427, 0.409, 1.58904),
    (15.57, 0.143, None),
    (1.06, 0.451, 1.6968),  # 10
    (-2.472, 0.228, 1.64769),
    (0.67, 0.521, None),
    (INF, 0.022, 1.523),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4624535A/embodiment-2")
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
