"""Camera lens, 7 elements, 8.469 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 5.92234

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, -0.00025214326, -4.5973696e-07, -4.0995636e-07, 1.5382467e-08, -3.6913561e-10, 0.0, 0.0),
    4: (0.0, -0.00022037489, -3.3178477e-06, -3.6883093e-08, -2.7560032e-09, -2.5144417e-11, 3.1084308e-12, -1.1517492e-13),
    12: (0.0, -0.00017434616, -3.4264171e-05, 1.1123196e-05, -2.3077836e-06, 2.375123e-07, -1.2310838e-08, 2.5431801e-10),
    13: (0.0, 0.0002501701, 6.8482079e-05, -3.0647236e-05, 5.7059095e-06, -6.0091107e-07, 3.2022198e-08, -6.6527674e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-46.41, 0.85, 1.571),  # 1
    (6.55795, 5.638, None),
    (22.51701, 2.402, 1.8062),
    (-16.28053, 0.79, None),
    (INF, 3.41, None),  # 5
    (18.6779, 3.258, 1.497),
    (-8.16992, 0.75, 1.7888),
    (-9.4806, 0.29, None),
    (-9.61268, 0.75, 1.7888),
    (10.02255, 4.005, 1.816),  # 10
    (-12.44593, 0.1, None),
    (9.32415, 2.652, 1.693),
    (7.18184, 2.707, None),
    (INF, 0.4, 1.5168),
    (INF, 3.225, None),  # 15
    (INF, 0.5, 1.5168),
    (INF, 0.55, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12449640B2/table-7")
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
lens = build(ROWS, angle=30.05)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
