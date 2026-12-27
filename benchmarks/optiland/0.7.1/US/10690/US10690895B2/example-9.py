"""US10690895B2/example-9: zoom lens, 17 elements, 12.438 to 98.119 mm, f/4.14 to 4.15. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d23, d26, d29
    1: (12.438, 4.144, 0.6, 34.928, 2.4, 4.485, 17.012),
    2: (34.965, 4.128, 22.3, 12.189, 9.868, 12.915, 18.052),
    3: (98.119, 4.147, 51.61, 1.321, 17.863, 12.627, 19.805),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -5.5689e-06, 1.3408e-07, -4.4733e-10, 7.1015e-13),
    7: (0.0, -3.7e-05, 6.4243e-08, 1e-11, 2.2609e-12),
    14: (0.0, -5.3982e-06, -2.45e-08, 2.2e-11, -3.0015e-14),
    15: (0.0, 2.4015e-05, -2.9581e-08, 2.3042e-11, 0.0),
    23: (0.0, 9.6902e-06, 1.3598e-08, -1.8927e-12, 3.3501e-13),
    27: (0.0, -3.7e-06, 3.8872e-08, -3.7481e-11, 0.0),
}  # fmt: skip


def rows(d5, d12, d23, d26, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (90.0, 2.3, (1.85478, 24.8)),  # 1
        (65.592, 7.382, (1.53775, 74.7)),
        (800.0, 0.15, None),
        (63.0, 5.131, (1.53775, 74.7)),
        (173.762, d5, None),  # 5
        (464.875, 1.5, (1.88202, 37.22)),
        (14.784, 7.45, None),
        (-20.119, 1.2, (1.618, 63.4)),
        (35.728, 5.0, (2.00069, 25.46)),
        (-33.69, 1.914, None),  # 10
        (-19.739, 1.3, (1.88202, 37.22)),
        (-42.267, d12, None),
        (INF, 1.5, None),  # 13: stop
        (23.0, 5.0, (1.58313, 59.38)),
        (-262.448, 3.259, None),  # 15
        (48.0, 3.715, (1.53775, 74.7)),
        (-44.5, 0.4, None),
        (85.095, 1.0, (1.91082, 35.25)),
        (15.097, 3.279, (1.48749, 70.23)),
        (45.596, 1.2, None),  # 20
        (23.87, 0.8, (1.85478, 24.8)),
        (17.905, 5.079, (1.58313, 59.38)),
        (-53.454, d23, None),
        (155.034, 0.9, (1.83481, 42.73)),
        (10.571, 3.278, (1.80809, 22.76)),  # 25
        (17.967, d26, None),
        (59.278, 9.078, (1.497, 81.54)),
        (-17.171, 1.3, (2.001, 29.13)),
        (-22.118, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10690895B2/example-9")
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
