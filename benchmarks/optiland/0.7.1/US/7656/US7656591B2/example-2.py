"""Camera lens, 9 elements, 41.2 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d18
    1: (1.01, 7.01, 56.499139),
    2: (7.58, 0.44, 78.420176),
}


def rows(d4, d9, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (71.182, 2.5, 1.7725),  # 1
        (33.485, 5.8, None),
        (102.661, 4.0, 1.75692),
        (-913.364, d4, None),
        (88.128, 2.0, 1.49782),  # 5
        (21.965, 17.0, None),
        (43.206, 4.5, 1.816),
        (628.34, 2.0, 1.57501),
        (59.241, d9, None),
        (59.135, 5.0, 1.603),  # 10
        (-43.39, 3.0, None),
        (INF, 4.0, None),
        (-28.586, 9.0, 1.71736),
        (72.203, 2.0, None),
        (-101.563, 3.5, 1.49782),  # 15
        (-26.164, 0.1, None),
        (686.431, 3.5, 1.83481),
        (-55.148, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7656591B2/example-2")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
print(json.dumps(out))
