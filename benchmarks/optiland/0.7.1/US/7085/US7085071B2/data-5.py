"""US7085071B2/data-5: zoom lens, 8 elements, 5.002 to 14.6 mm, f/2.8 to 4.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d4, d8, d9, d14, d16
    1: (5.00181, 2.8024, 32.5, 1.49907, 8.73759, 5.63898, 3.4364, 1.30034),
    2: (8.69975, 3.3822, 18.8, 6.02482, 4.20686, 3.47797, 5.66793, 1.23043),
    3: (14.59999, 4.2297, 11.5, 9.3364, 0.90027, 1.00063, 8.50206, 0.87307),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 4.6571e-04, -3.5976e-06, 2.1295e-08),
    3: (0.0, -3.1013e-04, -8.1037e-08, -1.0469e-08),
    5: (0.0, 5.3799e-04, -4.0307e-06, -3.6862e-07),
    6: (0.0, -6.5914e-04, -1.9883e-06, -3.4368e-06),
    10: (0.0, -4.7066e-04, 4.5364e-06, -4.8564e-06),
    11: (0.0, -2.994e-04, 2.4034e-06, -4.5396e-06),
}  # fmt: skip


def rows(d4, d8, d9, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (-12.4438, 10.8003, (1.84666, 23.78)),  # 1
        (INF, 0.15, None),
        (9.284, 2.8, (1.8061, 40.92)),
        (117.8804, d4, None),
        (-12.4847, 0.9, (1.8061, 40.92)),  # 5
        (4.8207, 0.7, None),
        (7.6884, 1.8, (1.7847, 26.29)),
        (-39.0595, d8, None),
        (INF, d9, None),  # 9: stop
        (8.1567, 2.5, (1.7432, 49.34)),  # 10
        (-21.6861, 0.15, None),
        (5.7511, 1.9998, (1.58913, 61.14)),
        (INF, 0.7, (1.84666, 23.78)),
        (3.5102, d14, None),
        (7.4387, 2.0, (1.618, 63.33)),  # 15
        (83.3687, d16, None),
        (INF, 1.05, (1.54771, 62.84)),
        (INF, 0.8, None),
        (INF, 0.8, (1.51633, 64.14)),
        (INF, 1.0, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7085071B2/data-5")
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
