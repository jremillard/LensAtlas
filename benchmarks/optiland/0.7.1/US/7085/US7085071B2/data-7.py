"""US7085071B2/data-7: zoom lens, 9 elements, 5.003 to 14.599 mm, f/2.79 to 3.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d4, d8, d11, d14, d17
    1: (5.00327, 2.7874, 32.7, 0.89789, 7.02554, 7.60185, 1.1991, 4.85516),
    2: (8.70141, 2.9911, None, 4.73864, 3.18395, 5.48916, 3.70255, 4.4672),
    3: (14.59861, 3.672, None, 6.92497, 0.99855, 0.99961, 11.15676, 1.4997),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 3.2457e-04, -2.3766e-06, 9.653e-09),
    3: (0.0, -3.1994e-04, -1.3962e-06, -2.3846e-08),
    5: (0.0, 1.7113e-03, -5.7828e-05, 1.0238e-06),
    6: (0.0, 6.9964e-04, 2.266e-06, -6.1362e-06),
    14: (0.0, -1.4803e-04, 4.4265e-06, 2.5493e-08),
    15: (0.0, -4.1739e-04, 4.7964e-06, -1.0438e-07),
}  # fmt: skip


def rows(d4, d8, d11, d14, d17):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (-14.5531, 11.4994, (1.74, 28.3)),  # 1
        (INF, 0.15, None),
        (8.2326, 3.0, (1.6935, 53.21)),
        (1360.9007, d4, None),
        (-17.3683, 0.9, (1.58313, 59.38)),  # 5
        (4.0794, 1.2997, None),
        (7.9053, 1.1, (1.84666, 23.78)),
        (12.2166, d8, None),
        (INF, 0.9, None),  # 9: stop
        (12.2928, 1.0, (1.48749, 70.23)),  # 10
        (164.2683, d11, None),
        (44.1794, 0.7, (1.84666, 23.78)),
        (10.0024, 2.2995, (1.6935, 53.21)),
        (-13.4933, d14, None),
        (6.8596, 2.3, (1.58313, 59.38)),  # 15
        (40.0, 0.7, (1.84666, 23.78)),
        (13.8516, d17, None),
        (INF, 1.05, (1.54771, 62.84)),
        (INF, 0.8, None),
        (INF, 0.8, (1.51633, 64.14)),  # 20
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7085071B2/data-7")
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
