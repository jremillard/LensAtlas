"""US8681432B2/example-1: zoom lens, 11 elements, 18.17 to 69.05 mm, f/2.89 to 5.94. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d5, d11, d19, d21
    1: (18.17, 2.89, 33.37, 1.07, 23.03, 13.02, 6.26),
    2: (35.12, 4.58, 20.87, 1.9, 9.06, 31.19, 3.9),
    3: (69.05, 5.94, 11.14, 17.23, 1.16, 44.17, 3.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -7.36552e-06, 1.33239e-08, 0.0, 0.0),
    7: (0.175713, -8.39318e-06, -1.17953e-08, -2.75012e-10, 9.21784e-13),
    12: (-0.0540526, -8.38299e-06, -4.05095e-08, 1.06809e-09, -8.62869e-12),
    13: (132.76, 3.41582e-06, 1.28e-08, 0.0, 0.0),
    21: (6.55609, 3.0991e-06, 2.03117e-08, -1.03594e-10, 6.24625e-13),
}  # fmt: skip


def rows(d5, d11, d19, d21):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (421.807, 1.9, (1.84666, 23.8)),  # 1
        (78.08, 3.06, (1.7725, 49.6)),
        (6648.973, 0.17, None),
        (59.747, 2.99, (1.7725, 49.6)),
        (786.209, d5, None),  # 5
        (1157.447, 1.5, (1.854, 40.4)),
        (16.239, 6.0, None),
        (-57.504, 1.04, (1.6968, 55.5)),
        (84.905, 0.06, None),
        (27.402, 2.54, (1.94595, 18)),  # 10
        (73.574, d11, None),
        (17.932, 2.81, (1.854, 40.4)),
        (167.615, 0.14, None),
        (13.651, 4.31, (1.7725, 49.6)),
        (-429.432, 0.58, (1.80518, 25.5)),  # 15
        (8.82, 1.62, None),
        (-339.608, 2.19, (1.56907, 71.3)),
        (-36.249, 1.24, None),
        (INF, d19, None),  # 19: stop
        (130.589, 5.75, (1.55332, 71.7)),  # 20
        (-47.989, d21, None),
        (INF, 2.3, (1.51633, 64.1)),
        (INF, 1.47, None),
        (INF, 1.47, (1.51633, 64.1)),
        (INF, 0.36, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8681432B2/example-1")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
