"""US20150097989A1/example-2: zoom lens, 9 elements, 12.48 to 30.72 mm, f/3.62 to 5.84. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d13, d15, d17
    1: (12.48, 3.62286, 18.2733, 4.9675, 4.6258, 14.19915),
    2: (19.5303, 4.70493, 8.9425, 8.6184, 8.2758, 14.1992),
    3: (30.72, 5.83562, 1.7736, 16.0093, 8.3258, 14.19922),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    3: (0.0, 0.00014055, -1.58941e-06, 6.43519e-09, -1.87697e-11, 0.0),
    4: (0.586836, 0.000115112, -1.97769e-06, 6.16703e-09, -4.93618e-11, 0.0),
    8: (0.0, 3.20964e-06, 2.93568e-06, -1.57598e-07, 3.09974e-09, 0.0),
    9: (0.0, 8.54042e-05, 2.80481e-06, -1.72924e-07, 3.57409e-09, 0.0),
    14: (0.0, -0.000230192, 9.60767e-06, -1.56985e-07, 9.91907e-10, 0.0),
    15: (0.0, -0.000170128, 7.65291e-06, -8.80044e-08, -1.1946e-09, 2.87826e-11),
}  # fmt: skip


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (25.114, 0.8, (1.90366, 31.3)),  # 1
        (9.322, 5.15, None),
        (-100, 0.65, (1.80755, 40.9)),
        (29.481, 0.7, None),
        (20.44, 2.0, (1.94595, 18)),  # 5
        (79.77, d6, None),
        (INF, 1.0, None),  # 7: stop
        (11.888, 2.0, (1.80755, 40.9)),
        (130.072, 2.92, None),
        (97.993, 0.6, (1.90366, 31.3)),  # 10
        (7.452, 0.01, (1.56732, 42.8)),
        (7.452, 2.8, (1.59282, 68.6)),
        (-16.348, d13, None),
        (-35.245, 0.8, (1.5436, 56)),
        (18.974, d15, None),  # 15
        (38.207, 3.87, (1.618, 63.4)),
        (-38.207, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US20150097989A1/example-2")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
