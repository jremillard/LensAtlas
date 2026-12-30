"""Zoom viewfinder, angular magnification 0.5 to 0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4
    1: (4.562, 0.6),
    2: (2.345, 3.406),
    3: (1.274, 5.868),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.0052, -0.00061645, 8.746e-05, -6.5747e-06, 5.2712e-07),
    4: (0.0212, 0.0014315, 9.0858e-05, -9.3088e-06, 1.3704e-06),
    5: (-0.0079, -0.00028448, -3.8411e-05, 8.5221e-06, -7.0129e-07),
    6: (0.1306, 0.00012329, -0.00011992, 3.4533e-05, -2.6934e-06),
    12: (-2.3828, -5.7708e-05, 1.0196e-06, -1.6073e-08, -3.085e-11),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-7.0651, 1.0006, 1.58423),  # 1
        (18.2161, d2, None),
        (5.3244, 3.3465, 1.52542),
        (-9.3855, d4, None),
        (10.3934, 1.6456, 1.58423),  # 5
        (9.3913, 0.9923, None),
        (INF, 10.7761, 1.52542),
        (INF, 1.5125, None),
        (INF, -0.1, None),
        (8.9577, 20.2534, 1.52542),  # 10
        (INF, 1.2903, None),
        (14.24, 2.7946, 1.49241),
        (-15.6165, 15.9201, None),
        (INF, 0.0, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6154314A/embodiment-13")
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
out["fr"] = focal_length(build(table[11:13], first=12))
out["gamma_1"] = None  # this program cannot calculate it
out["gamma_2"] = None  # this program cannot calculate it
out["gamma_3"] = None  # this program cannot calculate it
print(json.dumps(out))
