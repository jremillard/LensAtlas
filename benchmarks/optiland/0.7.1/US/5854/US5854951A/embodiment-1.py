"""Camera viewfinder with two magnifications, 0.50 and 0.56 times, 4 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d7
    1: (30.507, 1.0),
    2: (28.9339, 2.5727),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (1.0, 9.3987e-05, -1.6295e-06, 6.6035e-09),
}  # fmt: skip


def rows(d5, d7):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (-186.7059, 4.0, 1.6968),  # 1
        (-19.3597, 2.0, None),
        (14.3443, 21.3509, 1.51633),
        (-28.0, 0.1, None),
        (INF, d5, None),  # 5
        (21.0074, 3.0, 1.6968),
        (-20.4099, d7, None),
        (-14.2906, 1.0, 1.65844),
        (-67.572, 8.0, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5854951A/embodiment-1")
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
out["focal_length_eyepiece_1"] = focal_length(build(table[5:9], first=6))
table = rows(*POSITIONS[2])
out["focal_length_eyepiece_2"] = focal_length(build(table[5:9], first=6))
out["angular_magnification_1"] = None  # this program cannot calculate it
print(json.dumps(out))
