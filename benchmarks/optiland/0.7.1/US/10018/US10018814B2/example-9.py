"""US10018814B2/example-9: zoom lens, 16 elements, 16.48 to 58.22 mm, f/2.88 to 4.12. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d3, d9, d18, d20, d28
    1: (16.48, 2.88, 40.8, 1.0, 18.736, 3.0, 2.622, 3.371),
    2: (34.64, 4.0, None, 13.429, 5.55, 4.0, 8.667, 13.123),
    3: (58.22, 4.12, None, 24.874, 0.8, 8.4, 16.304, 16.343),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -4.69588e-05, 3.57214e-07, -1.35769e-09, -1.2334e-11),
    7: (0.0, -6.31417e-05, 4.33769e-07, -2.98689e-09, 0.0),
    10: (0.0, -3.33886e-05, -8.50862e-09, 6.57751e-11, -1.1013e-12),
    16: (0.0, 3.56341e-05, 2.95618e-08, 4.30018e-10, -3.03421e-12),
    21: (0.0, -4.67403e-05, -4.2918e-07, 6.51605e-09, -3.8005e-11),
    22: (0.0, -5.25513e-05, -5.32941e-07, 1.01564e-08, -6.3678e-11),
    24: (0.0, -3.65458e-06, 5.64899e-08, -2.32781e-09, 1.69874e-11),
}  # fmt: skip


def rows(d3, d9, d18, d20, d28):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (49.45687, 1.5, (1.94594, 18)),  # 1
        (36.05142, 7.422, (1.804, 46.6)),
        (182.73858, d3, None),
        (62.21144, 1.0, (1.804, 46.6)),
        (11.36518, 9.019, None),  # 5
        (-34.02591, 1.0, (1.72903, 54)),
        (59.56235, 0.635, None),
        (53.3598, 2.208, (1.94594, 18)),
        (-520.59677, d9, None),
        (48.74985, 3.2, (1.72903, 54)),  # 10
        (-39.98129, 1.8, None),
        (INF, 1.5, None),  # 12: stop
        (40.73217, 3.6, (1.48749, 70.3)),
        (55.90792, 1.0, (1.78472, 25.6)),
        (26.30167, 1.2, None),  # 15
        (53.91013, 2.184, (1.72903, 54)),
        (14.60197, 5.855, (1.49782, 82.6)),
        (-21.69065, d18, None),
        (42.13616, 1.825, (1.49782, 82.6)),
        (237.39522, d20, None),  # 20
        (47.1768, 2.761, (1.55332, 71.7)),
        (-706.5352, 1.5, None),
        (-100.28754, 1.0, (1.8208, 42.7)),
        (23.1855, 4.031, None),
        (31.73237, 3.065, (1.59319, 67.9)),  # 25
        (115.97342, 2.129, None),
        (33.27145, 4.2, (1.48749, 70.3)),
        (-144.40572, d28, None),
        (-26.64822, 0.9, (1.71736, 29.6)),
        (-33.43786, 13.038, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10018814B2/example-9")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
