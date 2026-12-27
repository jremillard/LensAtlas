"""US10634878B2/data-2: zoom lens, 9 elements, 15.45 to 43.7 mm, f/2.88 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d7, d13, d15, d17, d19
    1: (15.45, 2.88, 21.06, 2.0, 4.84, 2.65, 5.63, 8.23),
    2: (26.1, 4.0, 8.15, 1.41, 7.25, 4.27, 13.46, 5.9),
    3: (43.7, 5.77, 2.08, 0.54, 10.3, 3.2, 30.48, 3.32),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -3.20571e-05, -1.79053e-07, 9.94695e-10, 0.0),
    4: (0.0, -4.32412e-05, -2.39119e-07, 1.589e-09, -2.16213e-12),
    8: (0.0, -6.11718e-05, -4.42878e-07, -1.42054e-09, 0.0),
    9: (0.0, 2.38598e-05, -9.14994e-08, 0.0, 0.0),
    15: (0.0, 5.08822e-06, -7.86877e-08, 2.8242e-10, 0.0),
    18: (0.0, -2.39034e-05, -6.84167e-08, 0.0, 0.0),
    19: (0.0, 4.25742e-05, -2.29214e-07, 4.47635e-10, 0.0),
}  # fmt: skip


def rows(d6, d7, d13, d15, d17, d19):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (76.177, 0.85, (1.95375, 32.3)),  # 1
        (15.48, 4.33, None),
        (63.922, 1.4, (1.58254, 59.4)),
        (30.309, 0.15, None),
        (22.415, 2.1, (1.95906, 17.5)),  # 5
        (45.37, d6, None),
        (INF, d7, None),  # 7: stop
        (13.26, 2.5, (1.6935, 53.2)),
        (-252.514, 1.05, None),
        (19.577, 2.85, (2.001, 29.1)),  # 10
        (-14.122, 0.6, (1.85478, 24.8)),
        (8.753, 2.0, None),
        (INF, d13, None),
        (1159.801, 2.0, (1.76802, 49.2)),
        (-26.134, d15, None),  # 15
        (-28.232, 0.7, (1.8061, 33.3)),
        (-111.234, d17, None),
        (-61.614, 3.6, (1.5316, 55.8)),
        (-18.786, d19, None),
        (INF, 1.33, (1.51633, 64.1)),  # 20
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10634878B2/data-2")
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
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
print(json.dumps(out))
