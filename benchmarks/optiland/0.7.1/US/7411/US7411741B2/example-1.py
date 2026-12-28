"""US7411741B2/example-1: zoom lens, 10 elements, 5.06 to 17.4 mm, f/3.57 to 5.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d6, d11, d12, d19, d21
    1: (5.06, 3.57, 0.5, 5.96, 8.05, 3, 3.5),
    2: (9.39, 4.48, 3.94, 2.51, 5.47, 5.26, 3.82),
    3: (17.4, 5.1, 6.36, 0.1, 1.9, 9.15, 3.5),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    2: (0.0, -9.62954e-05, -9.91838e-07, 4.4403e-09, -1.56989e-10),
    5: (0.0, -8.95438e-05, 5.36299e-07, -4.29158e-08, 1.58586e-09),
    6: (0.0, 6.15799e-05, 1.51272e-06, -7.64944e-08, 2.20503e-09),
    13: (0.0, 7.75773e-05, -4.26074e-06, 1.19693e-06, -1.19729e-08),
    14: (0.0, 0.00063934, 8.68992e-08, 1.27478e-06, 0.0),
    20: (0.0, -0.000291158, 0.0, 0.0, 0.0),
    21: (0.0, -0.000522271, 4.57457e-06, 0.0, 0.0),
}


def rows(d6, d11, d12, d19, d21):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (39.5, 0.8, (2.0017, 20.6)),  # 1
        (9.307, 2.82, None),
        (INF, 9.0, (1.834, 37.16)),
        (INF, 0.2, None),
        (12.58, 2.91, (1.713, 53.87)),  # 5
        (-16.892, d6, None),
        (-21.881, 0.7, (1.883, 40.76)),
        (15.332, 1.15, None),
        (-12.701, 0.7, (1.883, 40.76)),
        (14.117, 1.8, (1.92286, 20.88)),  # 10
        (-22.374, d11, None),
        (INF, d12, None),  # 12: stop
        (8.306, 2.21, (1.60562, 43.72)),
        (-47.108, 0.2, None),
        (12.266, 2.94, (1.497, 81.54)),  # 15
        (-14.421, 0.1, None),
        (14.842, 2.14, (1.48749, 70.23)),
        (-17.807, 0.82, (1.92286, 20.88)),
        (4.864, d19, None),
        (9.403, 2.0, (1.497, 81.54)),  # 20
        (-87.995, d21, None),
        (INF, 0.5, (1.54771, 62.84)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.39, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7411741B2/example-1")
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
