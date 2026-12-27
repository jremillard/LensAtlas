"""US8587876B2/example-6: zoom lens, 9 elements, 4.89 to 23.4 mm, f/3.5 to 6.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d14, d16, d18
    1: (4.89, 3.5, 44.04, 19.3, 6.18, 1.16, 2.54),
    2: (10.8, 5.76, None, 9.24, 7.09, 10.47, 2.35),
    3: (23.4, 6.97, None, 0.71, 14.92, 13.24, 0.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.92254e-03, -3.05452e-05, 2.95162e-07, -1.96811e-10),
    2: (0.0, 3.00358e-04, 5.85037e-05, -2.09886e-06, 1.94417e-08),
    5: (0.0, -7.55038e-04, 6.27574e-06, 0.0, 0.0),
    6: (0.0, -5.69667e-04, 7.47124e-07, 0.0, 0.0),
    10: (0.0, -1.1664e-04, -5.81051e-06, 8.88556e-07, 6.10606e-09),
    11: (0.0, 3.62002e-04, -1.98208e-06, 6.94737e-07, 3.69823e-08),
    16: (0.0, 7.91854e-04, -1.78713e-05, 1.3793e-06, 0.0),
    18: (0.0, 1.3515e-03, 5.19416e-05, -1.13501e-06, 0.0),
    19: (0.0, -1.99872e-04, 8.28693e-06, 0.0, 0.0),
    20: (0.0, -2.69595e-03, 7.85161e-05, -5.57333e-07, 0.0),
}  # fmt: skip


def rows(d8, d14, d16, d18):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (-8.064, 0.97, (1.5311, 55.91)),  # 1
        (7.911, 2.31, None),
        (INF, 7.0, (1.883, 40.8)),
        (INF, 0.3, None),
        (38.761, 1.42, (1.63493, 23.9)),  # 5
        (-17.817, 0.1, None),
        (115.199, 0.5, (1.738, 32.26)),
        (19.007, d8, None),
        (INF, 0.7, None),  # 9: stop
        (7.442, 3.5, (1.497, 81.54)),  # 10
        (-16.608, 0.1, None),
        (12.189, 2.25, (1.5588, 62.55)),
        (-38.244, 0.5, (1.72825, 28.46)),
        (10.486, d14, None),
        (-7.127, 0.5, (1.48749, 70.23)),  # 15
        (117.173, d16, None),
        (-12.335, 0.96, (1.5311, 55.91)),
        (-6.212, d18, None),
        (22.356, 2.69, (1.5311, 55.91)),
        (-15.107, 0.35, None),  # 20
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8587876B2/example-6")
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
