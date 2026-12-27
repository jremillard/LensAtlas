"""US12578557B2/example-2: zoom lens, 24 elements, 24.73 to 116.36 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d7, d17, d18, d28, d33, d36, d39
    1: (24.73, 2.91, 37.39, 0.9, 40.7, 19.51, 10.18, 3.34, 13.36, 0.8),
    2: (39.98, 2.91, None, 10.57, 31.03, 10.63, 6.8, 1.5, 17.76, 10.5),
    3: (116.36, 2.91, None, 41.17, 0.43, 3.0, 2.3, 4.26, 27.79, 9.84),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    25: (0.0, 3.17809e-07, 6.04584e-10, -1.2521e-12, -1.01467e-14, 2.97341e-17),
    29: (0.0, -5.60367e-06, 1.76853e-09, -7.01013e-12, 1.89743e-14, -1.92142e-17),
    37: (0.0, -5.6202e-06, -1.34754e-09, -2.04562e-11, 3.24662e-14, -6.83028e-17),
}  # fmt: skip


def rows(d7, d17, d18, d28, d33, d36, d39):
    """Surfaces 1 to 41: radius, thickness, (index, Abbe number)."""
    return [
        (2087.789, 2.2, (2.001, 29.1)),  # 1
        (118.129, 8.4, (1.497, 81.5)),
        (-432.633, 0.15, None),
        (155.344, 5.06, (1.497, 81.5)),
        (-1452.229, 0.0, None),  # 5
        (78.029, 5.78, (1.816, 46.6)),
        (357.852, d7, None),
        (336.817, 1.4, (1.883, 40.8)),
        (29.285, 7.33, None),
        (-181.413, 1.0, (1.59522, 67.7)),  # 10
        (67.132, 0.11, None),
        (43.305, 3.0, (1.85478, 24.8)),
        (69.829, 5.87, None),
        (-37.04, 1.1, (1.497, 81.5)),
        (176.336, 0.35, None),  # 15
        (336.419, 3.27, (1.85478, 24.8)),
        (-75.335, d17, None),
        (INF, d18, None),  # 18: stop
        (51.1, 4.23, (1.7783, 23.9)),
        (646.565, 12.18, None),  # 20
        (31.714, 1.5, (2.00069, 25.5)),
        (22.464, 12.02, (1.497, 81.5)),
        (-39.484, 1.4, (1.92286, 18.9)),
        (-574.242, 1.87, None),
        (-183.377, 0.2, (1.5665, 37.6)),  # 25
        (-156.034, 4.62, (1.92286, 18.9)),
        (-32.348, 1.3, (1.84666, 23.8)),
        (162.389, d28, None),
        (113.215, 0.05, (1.59022, 30.1)),
        (131.87, 5.06, (1.497, 81.5)),  # 30
        (-120.504, 0.14, None),
        (65.847, 8.24, (1.7725, 49.6)),
        (-71.507, d33, None),
        (538.02, 4.63, (1.92286, 18.9)),
        (-59.131, 1.1, (1.738, 32.3)),  # 35
        (42.302, d36, None),
        (-36.742, 0.45, (1.59022, 30.1)),
        (-30.526, 1.6, (1.72916, 54.7)),
        (-148.485, d39, None),
        (107.754, 5.26, (1.497, 81.5)),  # 40
        (-117.305, 13.81, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12578557B2/example-2")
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
