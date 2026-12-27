"""US11221463B2/example-7: zoom lens, 14 elements, 8.15 to 24.68 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d8, d10, d20
    1: (8.15, 4.08, 57.71, 27.94, 13.5, 0.5),
    2: (14.18, 4.08, None, 11.36, 8.11, 14.28),
    3: (24.68, 4.08, None, 2.0, 6.07, 38.11),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -3.43865e-05, -3.68079e-08, 2.55895e-10, -8.1617e-13),
    5: (-0.797, -4.95879e-05, -4.41855e-08, -5.29346e-12, 1.13819e-12),
    9: (0.0, 3.69569e-06, 9.04789e-08, 0.0, 0.0),
    10: (0.0, 2.51498e-05, 9.2358e-08, 0.0, 0.0),
    12: (0.0, 5.82681e-06, 3.41682e-08, -7.95438e-12, 0.0),
    13: (0.0, 2.15542e-05, -1.29386e-08, -2.24696e-10, 0.0),
    21: (0.0, 4.58794e-06, -1.40579e-08, 0.0, 0.0),
    22: (0.0, 2.55308e-05, -5.81351e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d10, d20):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (60.399, 2.4, (1.7725, 49.6)),  # 1
        (19.618, 0.15, (1.62992, 35)),
        (15.962, 2.92, None),
        (16.911, 2.5, (1.7432, 49.34)),
        (9.274, 11.8, None),  # 5
        (-22.655, 1.8, (1.437, 95.1)),
        (36.531, 4.65, (1.90043, 37.37)),
        (-100.51, d8, None),
        (23.184, 2.0, (1.55332, 71.68)),
        (40.928, d10, None),  # 10
        (INF, 1.3, None),  # 11: stop
        (16.91, 5.94, (1.497, 81.54)),
        (-45.954, 1.95, None),
        (23.231, 2.0, (1.437, 95.1)),
        (-133.275, 1.0, (1.816, 46.62)),  # 15
        (22.755, 0.5, None),
        (31.764, 4.0, (1.497, 81.61)),
        (-11.945, 0.9, (1.816, 46.62)),
        (14.153, 3.0, (1.54072, 47.23)),
        (-18.427, d20, None),  # 20
        (49.7, 4.8, (1.4971, 81.56)),
        (-43.151, 1.0, None),
        (-114.851, 1.5, (2.001, 29.13)),
        (1165.189, 16.05, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11221463B2/example-7")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
