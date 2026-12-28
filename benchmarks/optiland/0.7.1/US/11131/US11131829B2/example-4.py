"""US11131829B2/example-4: zoom lens, 18 elements, 18.52 to 130.97 mm, f/3.4 to 5.88. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d13, d22, d24, d32
    1: (18.52, 3.4, 36.42, 0.89, 18.03, 3.81, 2.26, 10.93),
    2: (49.19, 4.74, 15.52, 16.95, 6.11, 2.56, 3.51, 25.03),
    3: (130.97, 5.88, 5.95, 34.25, 1.0, 4.87, 1.2, 37.77),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.48583e-05, -2.61475e-08, 2.16828e-10, 2.78779e-13),
    14: (0.0, -3.17509e-07, 1.88412e-07, -2.68426e-09, 1.49908e-11),
    15: (0.0, 1.06856e-05, 2.10923e-07, -3.1559e-09, 1.77518e-11),
    22: (0.0, 3.16443e-05, 1.86714e-07, -7.26255e-09, 7.76031e-11),
    23: (0.0, -2.76218e-05, 1.71253e-07, -1.56065e-08, 1.81299e-10),
}  # fmt: skip


def rows(d5, d13, d22, d24, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (100.47, 1.5, (1.95375, 32.3)),  # 1
        (44.988, 6.46, (1.497, 81.5)),
        (-394.474, 0.15, None),
        (42.255, 5.33, (1.6968, 55.5)),
        (309.974, d5, None),  # 5
        (167.105, 1.4, (1.8322, 40.1)),
        (12.387, 5.28, None),
        (-19.98, 1.0, (1.91082, 35.3)),
        (84.233, 0.15, None),
        (37.035, 4.53, (1.89286, 20.4)),  # 10
        (-22.741, 1.65, None),
        (-14.585, 0.9, (2.001, 29.1)),
        (-22.893, d13, None),
        (26.286, 2.29, (1.58313, 59.4)),
        (852.907, 2.15, None),  # 15
        (INF, 1.35, None),  # 16: stop
        (19.531, 8.63, (1.57099, 50.8)),
        (-86.468, 0.8, (1.91082, 35.3)),
        (24.707, 1.2, None),
        (16.065, 1.0, (1.84666, 23.9)),  # 20
        (10.861, 3.61, (1.58313, 59.4)),
        (-48.371, d22, None),
        (17.529, 2.36, (1.4971, 81.6)),
        (563.712, d24, None),
        (37.745, 0.7, (1.804, 46.6)),  # 25
        (12.672, 3.87, None),
        (-18.981, 4.21, (1.5927, 35.3)),
        (-8.481, 0.8, (1.7725, 49.6)),
        (-35.114, 0.15, None),
        (31.177, 5.32, (1.5927, 35.3)),  # 30
        (-29.29, 0.9, (1.91082, 35.3)),
        (-89.126, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11131829B2/example-4")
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
