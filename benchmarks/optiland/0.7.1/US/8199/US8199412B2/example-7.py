"""US8199412B2/example-7: zoom lens, 6 elements, 8.16 to 23.55 mm, f/2.85 to 5.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (8.16, 2.85, 30.265, 18.84, 8.02, 4.22),
    2: (9.71, 3.08, None, 14.95, 9.83, 4.07),
    3: (12.9, 3.49, None, 9.16, 12.51, 4.56),
    4: (16.95, 4.12, None, 5.74, 17.28, 4.02),
    5: (23.55, 5.12, None, 2.58, 24.39, 3.34),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.666, -2.15412e-05, 3.82323e-06, -1.33754e-07, 1.57468e-09),
    6: (0.0, -3.29456e-04, -6.21006e-06, -2.43365e-07, -5.51107e-09),
    7: (0.0, -1.03232e-04, -5.07309e-06, -2.79815e-07, -6.90727e-10),
    12: (0.0, 1.13575e-04, -4.19182e-06, 7.3337e-08, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (490.066, 1.2, (1.7433, 49.33)),  # 1
        (6.604, 1.85, None),
        (11.103, 2.63, (1.90366, 31.31)),
        (29.029, d4, None),
        (INF, 0.68, None),  # 5: stop
        (9.567, 2.91, (1.58313, 59.46)),
        (-19.577, 0.5, None),
        (8.957, 0.7, (1.72825, 28.46)),
        (3.817, 1.5, (1.816, 46.62)),
        (4.917, d10, None),  # 10
        (16.687, 1.65, (1.58313, 59.46)),
        (-117.694, d12, None),
        (INF, 0.86, (1.54771, 62.84)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),  # 15
        (INF, 0.43, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8199412B2/example-7")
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
