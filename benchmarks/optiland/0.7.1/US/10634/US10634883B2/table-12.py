"""Wide-angle lens, 3 elements, 1 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.286635

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.515, 0.0205028, -0.0284892, -0.035585),
    5: (0.0, -0.19673, -0.0238146, 6.47496),
    6: (0.0, 0.138288, -0.119826, 0.00155294),
    7: (0.0, 0.0576988, 0.069037, -0.0626161),
    8: (0.0, 0.0724342, 0.102764, 0.0108671),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (106.137, 0.34, 1.5311),  # 1
    (0.735, 0.56, None),
    (INF, 0.06, None),
    (INF, 0.03, None),
    (-55.915, 0.79, 1.5311),  # 5
    (-0.919, 0.11, None),
    (-215.906, 0.72, 1.5311),
    (-1.313, 1.72, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10634883B2/table-12")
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
lens = build(ROWS, angle=70.45)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
