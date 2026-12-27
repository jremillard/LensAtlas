"""US10895714B2/table-2: zoom lens, 18 elements, 9.06 to 353.84 mm, f/2.88 to 6.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, d7, d14, d15, d24, d27, d31
    1: (9.06, 2.88, 1.0, 43.36, 4.91, 4.33, 8.4, 3.99),
    2: (43.42, 5.0, 45.7, 10.5, 15.1, 3.93, 5.41, 23.84),
    3: (353.84, 6.49, 84.66, 0.68, 0.29, 1.49, 28.38, 19.78),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 2.47795e-05, -1.74662e-07, 9.26391e-10, -1.13242e-12),
    9: (0.0, 1.96953e-06, -2.74501e-07, 0.0, 0.0),
    16: (0.0, -2.26841e-05, -7.30345e-08, -2.65549e-10, -2.22745e-13),
    17: (0.0, 1.73755e-05, -5.51244e-08, 0.0, 0.0),
    27: (0.0, -3.65728e-06, 2.45181e-07, -9.54069e-09, 1.12175e-10),
    31: (0.0, -4.82489e-05, -6.71531e-07, 1.04746e-08, -1.18274e-10),
}  # fmt: skip


def rows(d7, d14, d15, d24, d27, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (277.034, 1.95, (1.83481, 42.73)),  # 1
        (78.236, 6.47, (1.497, 81.54)),
        (-579.585, 0.1, None),
        (76.297, 5.41, (1.43387, 95.1)),
        (702.461, 0.1, None),  # 5
        (79.014, 3.83, (1.497, 81.54)),
        (221.639, d7, None),
        (50.139, 1.0, (1.72903, 54.04)),
        (11.259, 8.95, None),
        (-17.165, 0.7, (1.59282, 68.63)),  # 10
        (290.855, 0.1, None),
        (35.241, 5.96, (1.75211, 25.05)),
        (-12.993, 0.6, (2.001, 29.13)),
        (-60.588, d14, None),
        (INF, d15, None),  # 15: stop
        (15.888, 2.97, (1.497, 81.61)),
        (-111.082, 4.65, None),
        (43.674, 1.66, (1.497, 81.54)),
        (-115.426, 4.17, None),
        (112.858, 0.45, (1.95375, 32.32)),  # 20
        (11.025, 2.66, (1.48749, 70.23)),
        (476.148, 2.6, None),
        (29.949, 1.52, (1.62004, 36.26)),
        (-72.38, d24, None),
        (49.927, 1.24, (1.67542, 34.82)),  # 25
        (-59.622, 0.6, (1.7725, 49.6)),
        (28.517, d27, None),
        (18.841, 0.5, (1.91082, 35.25)),
        (9.245, 5.82, (1.67542, 34.82)),
        (-11.373, 0.7, (1.85135, 40.1)),  # 30
        (30.744, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10895714B2/table-2")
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
