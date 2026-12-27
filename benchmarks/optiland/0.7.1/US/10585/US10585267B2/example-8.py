"""US10585267B2/example-8: zoom lens, 16 elements, 12.244 to 97.913 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d11, d13, d14, d25, d28
    1: (12.244, 4.08, 0.5, 3.8, 25.799, 10.0, 0.9, 8.784),
    2: (33.999, 4.08, 22.762, 4.474, 11.448, 4.5, 6.783, 18.262),
    3: (97.913, 4.077, 45.662, 5.453, 2.3, 1.3, 16.72, 20.348),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -2.7693e-06, 2.9856e-08, 9.2328e-11, -6.4661e-13, 8.2818e-16),
    7: (0.0, -3.0202e-05, 9.5013e-08, -4.1977e-09, 4.3705e-11, -1.5057e-13),
    12: (0.0, 3.8209e-07, 4.2208e-08, -5.1441e-11, 2.3087e-12, -9.5042e-15),
    13: (0.0, -3.4362e-06, 2.1412e-08, 1.1315e-11, 1.3243e-12, -1.5774e-14),
    15: (0.0, -2.0412e-05, -2.0015e-09, -1.1348e-11, 5.227e-13, 0.0),
    16: (0.0, 1.1753e-05, -3.1111e-09, 1.2603e-10, 4.1739e-13, 0.0),
    24: (0.0, -1.413e-05, -8.1541e-08, 5.4993e-10, 0.0, 0.0),
    25: (0.0, 1.3412e-05, -8.5609e-08, 5.9421e-10, 0.0, 0.0),
    26: (0.0, -3.0277e-06, -1.1757e-07, 3.7964e-09, -4.8507e-11, 2.5118e-13),
    29: (0.0, 1.2053e-05, -2.9814e-08, 5.1327e-10, -2.3174e-12, 0.0),
    30: (0.0, 1.7518e-05, -8.212e-08, 8.0231e-10, -2.9795e-12, 0.0),
}  # fmt: skip


def rows(d5, d11, d13, d14, d25, d28):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (67.413, 1.8, (1.90366, 31.32)),  # 1
        (48.16, 7.8, (1.497, 81.61)),
        (253.492, 0.15, None),
        (57.679, 6.0, (1.497, 81.61)),
        (314.896, d5, None),  # 5
        (500.0, 1.2, (1.80139, 45.45)),
        (13.385, 7.761, None),
        (-27.516, 1.1, (1.59282, 68.63)),
        (83.774, 0.15, None),
        (47.903, 3.4, (1.85478, 24.8)),  # 10
        (-44.791, d11, None),
        (-20.652, 0.9, (1.497, 81.61)),
        (-145.84, d13, None),
        (INF, d14, None),  # 14: stop
        (19.57, 6.062, (1.59201, 67.02)),  # 15
        (-55.071, 0.15, None),
        (28.961, 4.497, (1.497, 81.61)),
        (-126.266, 0.15, None),
        (183.932, 0.8, (1.883, 40.76)),
        (12.467, 3.819, (1.53775, 74.7)),  # 20
        (26.753, 0.9, None),
        (21.226, 0.9, (1.7847, 26.29)),
        (17.061, 0.1, None),
        (16.51, 5.0, (1.497, 81.61)),
        (-35.877, d25, None),  # 25
        (164.252, 0.8, (1.80139, 45.45)),
        (12.412, 2.1, (1.8081, 22.76)),
        (16.675, d28, None),
        (53.911, 6.0, (1.497, 81.61)),
        (-29.498, 15.45, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10585267B2/example-8")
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
