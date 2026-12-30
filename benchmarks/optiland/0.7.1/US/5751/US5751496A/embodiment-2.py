"""Zoom lens, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d21
    1: (0.16, 2.32, 0.71, 0.17, 0.5729691),
    2: (1.56, 0.92, 0.31, 0.57, 0.5708567),
    3: (2.38, 0.1, 0.74, 0.17, 0.5709276),
}

ASPHERES = {  # surface: K, A4, A6
    11: (-0.737073, -0.0129443, -0.00346986),
    16: (-0.677744, -0.0777956, -0.0374328),
    17: (1.36784, 0.00910119, -0.00952233),
}  # fmt: skip


def rows(d5, d10, d15, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (19.0827, 0.1707, 1.92307),  # 1
        (3.3575, 1.1341, 1.874),
        (-16.1214, 0.0366, None),
        (2.8929, 0.4878, 1.834),
        (5.8498, d5, None),  # 5
        (5.2732, 0.122, 1.883),
        (0.9313, 0.4839, None),
        (-1.1043, 0.122, 1.6516),
        (1.4818, 0.3976, 1.84666),
        (-15.3065, d10, None),  # 10
        (1.34447, 0.5732, 1.6691),
        (-16.067, 0.1707, None),
        (INF, 0.2195, None),
        (2.3854, 0.122, 1.92286),
        (1.2059, d15, None),  # 15
        (1.29378, 0.5341, 1.58313),
        (-2.42866, d17, None),
        (3.4768, 0.122, 1.84666),
        (1.405, 0.4268, None),
        (INF, 0.8537, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5751496A/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
