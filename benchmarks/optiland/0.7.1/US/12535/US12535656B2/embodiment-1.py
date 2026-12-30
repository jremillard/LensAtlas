"""Infrared projection lens of three plastic lenses, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.94  # um
STOP = 1
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-250.0, 0.059422, -1.6749, 10.662, -36.201, 62.483, -42.883),
    3: (1.7266, 0.012908, -0.17616, 0.4319, -0.48091, 0.23516, 0.012135),
    4: (-0.80731, -0.036435, -0.16382, 0.83822, -1.5848, 1.4484, -0.44527),
    5: (-1.0586, 0.011904, -0.070862, 0.11196, -0.09969, 0.042519, -0.0065074),
    6: (-6.6014, 0.039863, -0.013235, 0.00046853, 0.00080739, -0.00018755, 1.2425e-05),
    7: (29.578, -0.03929, 0.035114, -0.017851, 0.0048945, -0.0006872, 3.8428e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.12, None),  # 1
    (-8.849, 0.978, 1.6186),
    (-2.012, 0.653, None),
    (-0.682, 0.888, 1.6186),
    (-1.035, 0.042, None),  # 5
    (3.439, 1.602, 1.6186),
    (-20.159, 2.054, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12535656B2/embodiment-1")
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
out["image"] = focus(lens)
print(json.dumps(out))
