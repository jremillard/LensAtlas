"""Wide-angle lens, 14 elements, 1 mm, f/4.937. Optiland 0.7.1.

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
    11: (0.0, 0.32272, -38.786, 638.12, -10643.0),
    13: (0.0, 1.39282, 36.356, -720.12, 15382.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.4832, 0.1016, 1.6433),  # 1
    (0.6274, 0.0773, None),
    (1.423, 0.0323, 1.755),
    (0.3337, 0.1054, None),
    (0.4398, 0.0836, 1.8807),  # 5
    (1.2063, 0.0523, None),
    (2.051, 0.0378, 1.6129),
    (0.1739, 0.0884, 1.5567),
    (1.0724, 0.0189, 1.7755),
    (3.1058, 0.0243, 1.7847),  # 10
    (18.287219, 0.0204, None),
    (INF, 0.0417, None),
    (5.439394, 0.0243, 1.7847),
    (-3.1058, 0.0189, 1.8807),
    (-1.0724, 0.0938, 1.5567),  # 15
    (-0.1739, 0.0323, 1.6129),
    (-2.051, 0.0709, None),
    (-1.9043, 0.0852, 1.8807),
    (-0.4931, 0.2229, None),
    (-0.3584, 0.0323, 1.7885),  # 20
    (-1.1833, 0.0018, None),
    (-1.1792, 0.126, 1.6433),
    (-1.2623, 0.3225, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4331391A/example-1")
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
