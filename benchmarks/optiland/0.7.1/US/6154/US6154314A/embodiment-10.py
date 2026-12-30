"""Zoom viewfinder, angular magnification 0.56 to 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4
    1: (5.5709, 0.9916),
    2: (2.728, 3.4562),
    3: (1.3556, 5.593),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0173, -0.0011593, -2.6573e-05, 1.6992e-06, -1.8168e-07),
    4: (0.0195, 0.00041582, -3.076e-05, 1.5584e-06, -9.1562e-08),
    5: (-0.0193, -0.00065796, -2.7638e-05, 1.6259e-05, -1.7883e-06),
    6: (0.1287, -0.00073665, 5.2082e-05, 1.462e-05, -2.0208e-06),
    14: (-1.7732, 7.6205e-05, 1.8825e-06, 1.6867e-08, -8.9258e-10),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-9.4301, 1.0111, 1.58423),  # 1
        (13.4405, d2, None),
        (6.717, 4.6317, 1.52542),
        (-7.0589, d4, None),
        (14.2395, 1.3268, 1.58423),  # 5
        (10.8131, 0.92, None),
        (INF, 12.0, 1.52542),
        (INF, 1.2456, None),
        (INF, -0.1, None),
        (9.0451, 18.0202, 1.52542),  # 10
        (INF, 0.3, None),
        (14.7188, 0.6654, 1.58423),
        (9.3949, 0.4, None),
        (8.1059, 3.3791, 1.49241),
        (-13.8171, 14.45, None),  # 15
        (INF, 0.0, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6154314A/embodiment-10")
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
out["fr"] = focal_length(build(table[11:15], first=12))
out["gamma_1"] = None  # this program cannot calculate it
out["gamma_2"] = None  # this program cannot calculate it
out["gamma_3"] = None  # this program cannot calculate it
print(json.dumps(out))
