"""US10175464B2/embodiment-2: zoom lens, 10 elements, 15.45 to 44.45 mm, f/3.6 to 6.44. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d6, d14, d16, d18
    1: (15.45, 3.6, 24.69, 1.5, 6.83, 3.81),
    2: (30.0, 5.0, 6.95, 2.88, 5.45, 16.28),
    3: (44.45, 6.44, 1.0, 3.64, 4.7, 28.81),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -2.97429e-05, -3.81377e-07, 8.19005e-09, -4.63624e-11, -2.32074e-14),
    4: (0.0, -6.53077e-05, -4.60881e-07, 1.0077e-08, -8.77115e-11, 1.58853e-13),
    13: (0.0, -1.59675e-04, 1.60226e-06, 1.00496e-07, -6.92626e-10, 0.0),
    14: (0.0, 1.74475e-05, 2.77834e-06, 3.74502e-08, 4.48867e-10, 0.0),
    17: (0.0, 3.23554e-04, 2.71515e-06, -5.02802e-07, 1.32229e-08, -1.31432e-10),
    18: (0.0, 3.58547e-04, 1.02352e-06, -2.88766e-07, 6.60305e-09, -5.33924e-11),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (44.088, 1.5, (1.804, 46.6)),  # 1
        (12.024, 7.25, None),
        (305.869, 2.16, (1.52996, 55.8)),
        (60.539, 0.2, None),
        (44.129, 1.95, (1.92286, 20.9)),  # 5
        (124.704, d6, None),
        (177.683, 1.41, (1.48749, 70.2)),
        (-58.229, 1.0, None),
        (13.551, 3.21, (1.7725, 49.6)),
        (-58.777, 0.93, (1.85478, 24.8)),  # 10
        (42.811, 1.0, None),
        (INF, 2.4, None),  # 12: stop
        (-42.45, 1.59, (1.58313, 59.4)),
        (-16.814, d14, None),
        (40.26, 0.7, (2.001, 29.1)),  # 15
        (17.774, d16, None),
        (-21.539, 1.3, (1.58313, 59.4)),
        (-46.946, d18, None),
        (-86.066, 4.0, (1.62041, 60.3)),
        (-26.339, 0.2, None),  # 20
        (INF, 11.36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10175464B2/embodiment-2")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
