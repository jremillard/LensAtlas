"""Miniature camera lens, 3 elements, 1.919 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.783265

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (8.4794, -0.82047, 19.428, -335.7, 3283.5, -19302.0, 69529.0, -150370.0, 179310.0, -90635.0),
    3: (111.92, -0.99694, 30.961, -615.36, 8063.7, -70918.0, 411090.0, -1490700.0, 3036900.0, -2634500.0),
    5: (-0.88805, -0.25192, 2.6243, -62.254, 558.68, -2932.9, 9426.1, -17670.0, 17569.0, -7111.5),
    6: (-2.4191, 0.14969, -10.876, 105.09, -656.72, 2622.2, -6591.8, 10016.0, -8330.0, 2897.9),
    7: (-1.9603, -1.0573, 1.3831, -1.0898, 0.74793, -0.7632, 0.77348, -0.47805, 0.15327, -0.019787),
    8: (-3.3184, -0.64581, 1.0544, -1.3477, 1.3447, -1.009, 0.5316, -0.18112, 0.035502, -0.0030381),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.435, None),  # 1
    (2.445, 0.371, 1.5444),
    (-6.304, 0.064, None),
    (INF, 0.591, None),  # 4: stop
    (-1.196, 0.536, 1.5444),  # 5
    (-0.503, 0.054, None),
    (0.881, 0.224, 1.64),
    (0.438, 0.629, None),
    (INF, 0.21, 1.5168),
    (INF, 0.263, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11644644B2/table-13")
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
lens = build(ROWS, angle=42.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
