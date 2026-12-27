"""US8526116B2/example-16: zoom lens, 13 elements, 5.04 to 48.48 mm, f/3.72 to 7.08. Optiland
0.7.1.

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
    1: (5.04, 3.72, 38.99, 0.37, 12.55, 11.38, 2.64, 1.67),
    2: (13.97, 5.89, None, 6.41, 6.51, 6.27, 4.72, 4.69),
    3: (48.48, 7.08, None, 12.4, 0.51, 0.48, 9.46, 5.74),
}

ASPHERES = {  # surface: K, A4, A6
    5: (0.0, -9.72583e-05, -1.14815e-06),
    6: (0.0, -1.649e-04, 5.12672e-10),
    7: (0.0, -1.63782e-05, -1.43472e-07),
    8: (0.0, 8.0467e-05, -1.85197e-06),
    9: (0.0, -2.17142e-04, -9.09137e-08),
    10: (0.0, -1.64195e-04, 5.14316e-06),
    16: (0.0, 6.59237e-05, -4.72725e-07),
    17: (0.0, 3.75225e-04, -7.37063e-06),
    25: (0.0, 3.50837e-04, -1.51972e-05),
    26: (0.0, 7.20378e-04, -1.46566e-05),
}  # fmt: skip


def rows(d8, d14, d15, d21, d24):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (-112.366, 0.5, (1.91082, 35.25)),  # 1
        (18.296, 1.47, None),
        (INF, 13.0, (2.001, 29.14)),
        (INF, 0.2, None),
        (82.022, 2.39, (1.4971, 81.56)),  # 5
        (-16.273, 0.2, None),
        (15.352, 1.72, (1.55332, 71.68)),
        (1427.365, d8, None),
        (-250203.591, 0.39, (1.75501, 51.16)),
        (8.727, 1.62, None),  # 10
        (-9.152, 0.39, (1.59282, 68.63)),
        (26.976, 0.2, None),
        (17.142, 1.32, (1.92286, 20.88)),
        (-973.07, d14, None),
        (INF, d15, None),  # 15: stop
        (6.192, 2.79, (1.58313, 59.38)),
        (-146.606, 0.2, None),
        (5.81, 2.92, (1.48749, 70.23)),
        (-7.862, 0.4, (1.883, 40.8)),
        (3.212, 2.13, (1.497, 81.54)),  # 20
        (-16.4, d21, None),
        (15354.346, 1.41, (1.76182, 26.52)),
        (-6.166, 0.43, (1.8044, 39.59)),
        (5.92, d24, None),
        (24.669, 2.43, (1.53172, 48.84)),  # 25
        (-7.051, 2.37, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8526116B2/example-16")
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
