"""Wide-angle lens, 3 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.356799

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.9, 0.00495085, -0.00354696, -0.00397464),
    5: (0.0, -0.0230588, -0.0135828, -0.738038),
    6: (0.0, 0.0698964, -0.00116998, -0.00138931),
    7: (0.0, -0.000870514, 0.00519781, 6.56479e-05),
    8: (0.0, 0.0502615, 0.0326949, -0.000276133),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-661.199, 0.4, 1.5311),  # 1
    (0.72, 0.71, None),
    (INF, 0.07, None),
    (INF, 0.04, None),
    (3.204, 1.2, 1.5311),  # 5
    (-1.168, 0.13, None),
    (6.612, 0.91, 1.5311),
    (-1.99, 1.63, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10488634B2/table-14")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=80.3)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
