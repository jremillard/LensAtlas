"""Zoom viewfinder of a camera. Optiland 0.7.1.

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

POSITIONS = {  # d2, d4, d6
    1: (11.269, 0.933, 11.523),
    2: (5.127, 10.686, 7.911),
    3: (0.8, 20.118, 2.807),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-4.123, 0.00013895, -4.666e-06, 1.3285e-07, -1.185e-09),
    5: (0.0, -0.00024951, 5.7378e-06, -1.1119e-07, 3.9585e-10),
    10: (0.0, -8.2408e-05, 3.4134e-08, -4.2531e-08, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (68.4137, 1.4248, 1.49216),  # 1
        (16.4468, d2, None),
        (15.1289, 3.8, 1.49216),
        (-17.1758, d4, None),
        (28.3303, 3.0, 1.49216),  # 5
        (-33.3135, d6, None),
        (INF, 8.0, None),
        (37.0672, 34.0321, 1.49216),
        (-19.7062, 0.2101, None),
        (7.8399, 2.3824, 1.49216),  # 10
        (7.9014, 15.02, None),
        (INF, 0.0, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US4906078A/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
out["fii"] = focal_length(build(table[7:11], first=8))
out["fi_1"] = focal_length(build(table[0:6], first=1))
table = rows(*POSITIONS[3])
out["fi_3"] = focal_length(build(table[0:6], first=1))
print(json.dumps(out))
