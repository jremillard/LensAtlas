"""US7177094B2/example-8: zoom lens, 9 elements, 6.007 to 14.498 mm, f/2.84 to 4.31. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d7, d13, d15
    1: (6.00723, 2.8379, 32.7, 13.98735, 1.39974, 7.26137),
    2: (9.32846, 3.5413, 21.5, 7.36539, 9.60703, 5.6911),
    3: (14.49784, 4.3096, 13.9, 1.49963, 5.93291, 15.21593),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -4.716e-05, -7.1255e-07, -6.5873e-09),
    9: (0.0, -2.1357e-04, -2.1714e-06, -1.6484e-07),
    16: (0.0, -1.4451e-04, 1.3508e-06, -6.3819e-08),
}  # fmt: skip


def rows(d7, d13, d15):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (19.1761, 1.2, (1.7859, 44.2)),  # 1
        (8.5695, 2.9, None),
        (INF, 12.5, (1.7859, 44.2)),
        (INF, 0.3, None),
        (-46.5888, 0.9, (1.58267, 46.42)),  # 5
        (10.3343, 1.9, (1.84666, 23.78)),
        (26.0699, d7, None),
        (INF, 1.0, None),  # 8: stop
        (6.0465, 2.5, (1.7432, 49.34)),
        (13.0, 0.7, (1.84666, 23.78)),  # 10
        (5.63, 0.8, None),
        (15.1088, 1.5, (1.72916, 54.68)),
        (-28.7654, d13, None),
        (12.4863, 1.4, (1.48749, 70.23)),
        (17.7361, d15, None),  # 15
        (24.3278, 2.1, (1.7432, 49.34)),
        (-12.0, 0.8, (1.78472, 25.68)),
        (-75.9792, 0.66, None),
        (INF, 1.44, (1.54771, 62.84)),
        (INF, 0.8, None),  # 20
        (INF, 0.6, (1.51633, 64.14)),
        (INF, 1.36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7177094B2/example-8")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
