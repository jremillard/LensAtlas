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
EPD = 0.285538

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.906, -0.00236512, -2.90489e-06, -5.42733e-06),
    5: (0.0, 0.00531947, 0.00711363, -0.78171),
    6: (0.0, 0.0367604, -6.6812e-05, -0.00138305),
    7: (0.0, 0.00454657, 2.82928e-05, 2.15239e-05),
    8: (0.0, 0.0682817, 0.0158918, 0.000542154),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (40.062, 0.4, 1.5311),  # 1
    (0.691, 0.66, None),
    (INF, 0.07, None),
    (INF, 0.07, None),
    (4.279, 1.23, 1.5311),  # 5
    (-1.219, 0.13, None),
    (3.929, 0.92, 1.5311),
    (-2.205, 1.69, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10488634B2/table-11")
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
lens = build(ROWS, angle=82.25)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
