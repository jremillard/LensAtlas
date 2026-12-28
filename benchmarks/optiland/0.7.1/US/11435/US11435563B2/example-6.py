"""US11435563B2/example-6: zoom lens, 21 elements, 24.72 to 67.89 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d25, d32, d34, d38
    1: (24.72, 2.91, 41.19, 0.8, 21.38, 10.26, 3.26, 13.34, 11.81),
    2: (44.0, 2.91, 26.18, 13.68, 9.79, 5.13, 1.6, 13.18, 25.49),
    3: (67.89, 2.91, 17.67, 22.79, 2.4, 2.92, 1.52, 14.72, 32.56),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (0.0, -3.09311e-06, -6.65217e-09, 7.68245e-11, -6.17793e-13, 1.41111e-15),
    21: (0.0, 1.04987e-06, 2.57585e-09, 1.19022e-11, -1.58862e-13, 3.31359e-16),
    32: (0.0, 2.12494e-05, -4.06724e-09, 1.71519e-10, -8.20748e-13, 2.23488e-15),
    35: (0.0, -1.88097e-05, -7.50395e-08, 2.69885e-10, -3.87404e-13, -3.53425e-15),
    36: (0.0, -2.16693e-05, -4.3837e-08, 2.90076e-10, -1.04223e-12, 8.31587e-16),
}  # fmt: skip


def rows(d5, d14, d25, d32, d34, d38):
    """Surfaces 1 to 38: radius, thickness, (index, Abbe number)."""
    return [
        (163.747, 2.1, (1.80809, 22.8)),  # 1
        (76.393, 6.66, (1.7725, 49.6)),
        (314.611, 0.15, None),
        (54.215, 6.25, (1.72916, 54.7)),
        (163.896, d5, None),  # 5
        (110.644, 1.35, (1.883, 40.8)),
        (18.492, 9.51, None),
        (-66.95, 1.3, (1.53775, 74.7)),
        (24.452, 3.92, (1.85478, 24.8)),
        (69.659, 3.89, None),  # 10
        (-87.715, 2.8, (1.883, 40.8)),
        (-33.772, 0.67, None),
        (-27.851, 1.35, (1.76802, 49.2)),
        (-66.782, d14, None),
        (INF, 0.4, None),  # 15: stop
        (77.594, 2.67, (1.883, 40.8)),
        (-350.928, 0.15, None),
        (40.469, 7.9, (1.497, 81.5)),
        (-30.926, 1.4, (1.95375, 32.3)),
        (-75.206, 1.02, None),  # 20
        (-136.054, 1.9, (1.76802, 49.2)),
        (46.997, 1.47, (1.90366, 31.3)),
        (62.061, 1.5, None),
        (56.911, 2.32, (1.53775, 74.7)),
        (190.495, d25, None),  # 25
        (28.522, 7.27, (1.497, 81.5)),
        (-98.413, 0.35, None),
        (52.03, 4.03, (1.59522, 67.7)),
        (-140.294, 0.15, None),
        (140.912, 4.93, (1.53775, 74.7)),  # 30
        (-34.429, 1.45, (1.854, 40.4)),
        (10000.0, d32, None),
        (55.873, 0.88, (1.95375, 32.3)),
        (24.522, d34, None),
        (-46.075, 1.7, (1.58313, 59.4)),  # 35
        (-3044.392, 0.15, None),
        (-500.0, 3.5, (2.00069, 25.5)),
        (-61.899, d38, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11435563B2/example-6")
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
