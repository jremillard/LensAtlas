"""US8149515B2/example-1: zoom lens, 12 elements, 7.01 to 65.9 mm, f/3.1 to 5.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, d5, d11, d13, d22, d25
    1: (7.01, 3.1, 0.6, 11.73, 16.87, 6.21, 5.17),
    2: (35.82, 4.3, 9.94, 2.39, 4.31, 15.74, 8.15),
    3: (65.9, 5.22, 12.01, 0.31, 1.8, 23.92, 2.51),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.530134, -1.20991e-05, 4.32018e-08, -1.23062e-08, 1.6131e-10),
    14: (-0.335905, -4.82963e-05, -6.54168e-07, -9.30211e-09, 0.0),
    19: (-0.33088, -4.79598e-05, 2.84402e-06, -1.29374e-07, 4.9675e-09),
    23: (-0.134241, 1.69409e-06, 7.75735e-07, -2.20352e-08, 3.1521e-10),
}  # fmt: skip


def rows(d5, d11, d13, d22, d25):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (45.491, 1.2, (1.84666, 23.8)),  # 1
        (21.92, 4.28, (1.59201, 67)),
        (-428.082, 0.05, None),
        (21.101, 2.89, (1.7725, 49.6)),
        (94.188, d5, None),  # 5
        (106.997, 0.7, (1.883, 40.8)),
        (8.765, 3.41, None),
        (-17.734, 0.55, (1.816, 46.6)),
        (19.9, 0.12, None),
        (15.052, 1.9, (2.14352, 17.8)),  # 10
        (70.0, d11, None),
        (INF, 8.5, (1.834, 37.2)),
        (INF, d13, None),
        (7.353, 3.1, (1.58913, 61.1)),
        (-31.175, 0.24, None),  # 15
        (-59.294, 0.7, (1.7495, 35.3)),
        (11.945, 1.67, None),
        (INF, 4.0, None),  # 18: stop
        (10.412, 3.58, (1.497, 81.6)),
        (-43.813, 1.76, None),  # 20
        (-7.05, 0.7, (1.713, 53.9)),
        (-14.153, d22, None),
        (19.732, 3.25, (1.6935, 53.2)),
        (-30.172, 0.6, (1.84666, 23.8)),
        (-152.579, d25, None),  # 25
        (INF, 0.31, (1.54427, 70.6)),
        (INF, 0.5, (1.494, 75)),
        (INF, 0.4, None),
        (INF, 0.5, (1.49831, 65.1)),
        (INF, 0.12, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8149515B2/example-1")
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
