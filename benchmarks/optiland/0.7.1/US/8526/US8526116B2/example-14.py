"""US8526116B2/example-14: zoom lens, 13 elements, 5.06 to 48.54 mm, f/3.98 to 7.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d8, d14, d15, d21, d24
    1: (5.06, 3.98, 38.92, 0.37, 13.62, 10.93, 3.73, 1.55),
    2: (14.0, 4.49, None, 6.58, 7.42, 5.59, 5.66, 4.96),
    3: (48.54, 7.2, None, 13.49, 0.51, 0.48, 9.86, 5.85),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -4.55241e-05, -2.3378e-08, 1.48317e-08),
    6: (0.0, -1.68731e-04, 1.416e-06, 6.57008e-10),
    7: (0.0, 2.06812e-05, 1.79092e-06, -8.19542e-09),
    8: (0.0, 1.70175e-04, -2.4146e-08, 0.0),
    9: (0.0, -5.26699e-05, -3.68749e-06, 0.0),
    10: (0.0, 5.82584e-06, -3.53034e-06, 0.0),
    16: (0.0, -1.66951e-04, -1.0454e-06, -5.80901e-08),
    17: (0.0, 1.60669e-04, -7.77575e-07, 1.18726e-08),
    25: (0.0, 3.00054e-04, 9.96891e-06, -4.89032e-07),
    26: (0.0, 3.83113e-04, 1.67824e-05, -6.61553e-07),
}  # fmt: skip


def rows(d8, d14, d15, d21, d24):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (-132.623, 0.5, (1.91082, 35.25)),  # 1
        (18.296, 1.47, None),
        (INF, 13.0, (2.001, 29.14)),
        (INF, 0.2, None),
        (43.27, 2.21, (1.4971, 81.56)),  # 5
        (-22.037, 0.2, None),
        (14.958, 1.75, (1.55332, 71.68)),
        (7727.761, d8, None),
        (-145.984, 0.41, (1.85135, 40.1)),
        (8.728, 1.62, None),  # 10
        (-9.318, 0.39, (1.59282, 68.63)),
        (30.708, 0.2, None),
        (20.76, 1.56, (1.92286, 20.88)),
        (-46.693, d14, None),
        (INF, d15, None),  # 15: stop
        (6.557, 2.69, (1.58313, 59.38)),
        (-26.447, 0.2, None),
        (9.627, 2.44, (1.59551, 39.24)),
        (-8.768, 0.4, (1.91082, 35.25)),
        (4.168, 2.13, (1.497, 81.54)),  # 20
        (-19.88, d21, None),
        (23.443, 1.4, (1.64769, 33.79)),
        (-6.484, 0.43, (1.883, 40.76)),
        (6.015, d24, None),
        (22.243, 2.43, (1.53172, 48.84)),  # 25
        (-8.736, 2.37, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8526116B2/example-14")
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
