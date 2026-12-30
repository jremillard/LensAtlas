"""Wide-angle lens, 14 elements, 1 mm, f/4.983. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 0.55853, -33.279, -144.42, 15586.0),
    13: (0.0, 1.63547, 28.942, -42.037, 1715.6),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.4736, 0.1018, 1.6032),  # 1
    (0.6391, 0.0724, None),
    (1.3925, 0.0317, 1.7885),
    (0.3324, 0.1074, None),
    (0.4278, 0.0819, 1.8807),  # 5
    (1.1822, 0.0493, None),
    (2.01, 0.0371, 1.6129),
    (0.1704, 0.0866, 1.5567),
    (1.051, 0.0185, 1.7755),
    (1.8631, 0.0238, 1.7847),  # 10
    (13.622122, 0.0204, None),
    (INF, 0.0388, None),
    (5.417852, 0.0238, 1.7847),
    (-2.5951, 0.0185, 1.8807),
    (-1.051, 0.0919, 1.5567),  # 15
    (-0.1704, 0.0371, 1.6129),
    (-2.01, 0.0686, None),
    (-1.9008, 0.0819, 1.8807),
    (-0.4844, 0.2172, None),
    (-0.3514, 0.0317, 1.7885),  # 20
    (-1.1862, 0.0034, None),
    (-1.1378, 0.1223, 1.6433),
    (-1.2371, 0.3374, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4331391A/example-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
