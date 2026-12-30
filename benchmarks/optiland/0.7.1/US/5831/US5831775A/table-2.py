"""Camera lens, 9 elements, 90 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (76.1, 3.7, 1.6935),  # 1
    (-4335.526, 6.4, None),
    (28.271, 4.9, 1.6968),
    (73.48, 0.85, None),
    (169.43, 1.7, 1.64831),  # 5
    (24.242, 21.96, None),
    (-25.586, 1.7, 1.62588),
    (-270.0, 6.2, 1.6935),
    (-34.992, 0.1, None),
    (195.639, 3.7, 1.6935),  # 10
    (-63.146, 0.9, None),
    (-78.904, 3.0, 1.78472),
    (-46.0, 10.9, None),
    (-33.88, 1.7, 1.80454),
    (107.122, 0.85, None),  # 15
    (92.5, 4.0, 1.76684),
    (-105.185, 37.47002, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5831775A/table-2")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
