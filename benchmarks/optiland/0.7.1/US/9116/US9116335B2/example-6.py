"""US9116335B2/example-6: zoom lens, 12 elements, 4.53 to 90.1 mm, f/3.1 to 7.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d11, d19, d21, d24
    1: (4.53, 3.1, 0.58, 16.89, 1.61, 2.14, 6.33),
    2: (17.67, 4.96, 12.23, 5.54, 6.07, 6.31, 9.76),
    3: (90.1, 7.46, 24.21, 0.1, 10.86, 15.43, 3.56),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.435075, -2.37954e-04, -5.85961e-06, -1.90896e-07, 1.43676e-08),
    11: (-31.4496, -3.74365e-04, -9.84448e-06, 2.76983e-07, -1.49358e-09),
    12: (-1.017, -4.14614e-04, -1.54346e-05, -1.09721e-06, 1.05705e-07),
    13: (-28.4295, -6.91609e-04, -2.55995e-05, 1.8576e-06, 4.19133e-08),
    17: (0.136129, 1.73512e-03, -2.95783e-05, 2.30519e-05, 4.91735e-07),
    18: (-3026.08, 1.05336e-03, 1.98544e-05, 1.00614e-05, 7.68646e-07),
}  # fmt: skip


def rows(d5, d11, d19, d21, d24):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (35.064, 0.78, (1.84666, 23.9)),  # 1
        (23.171, 3.2, (1.497, 81.5)),
        (-185.48, 0.13, None),
        (32.338, 2.02, (1.713, 53.9)),
        (93.649, d5, None),  # 5
        (-143.439, 0.42, (1.804, 46.6)),
        (5.512, 2.88, None),
        (-24.674, 0.4, (1.72916, 54.7)),
        (10.754, 0.1, None),
        (9.284, 2.05, (1.6355, 23.9)),  # 10
        (-41.336, d11, None),
        (6.274, 1.47, (1.61405, 55)),
        (38.359, 0.73, None),
        (INF, 0.72, None),  # 14: stop
        (6.383, 0.5, (1.6355, 23.9)),  # 15
        (3.896, 0.73, None),
        (7.827, 1.22, (1.497, 81.5)),
        (-95.885, 0.2, None),
        (INF, d19, None),
        (113.86, 0.4, (1.883, 40.8)),  # 20
        (18.066, d21, None),
        (14.478, 2.54, (1.7725, 49.6)),
        (-39.691, 0.5, (1.92286, 18.9)),
        (-165.955, d24, None),
        (INF, 1.0, (1.51633, 64.1)),  # 25
        (INF, 1.2, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9116335B2/example-6")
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
    # From surface 24, the last one with power.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(thickness for _, thickness, _ in table[23:-1])
    )
print(json.dumps(out))
