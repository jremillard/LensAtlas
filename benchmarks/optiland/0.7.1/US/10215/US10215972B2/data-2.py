"""US10215972B2/data-2: zoom lens, 17 elements, 18.56 to 145.41 mm, f/3.6 to 6.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d18, d21, d24, d27, d29
    1: (18.56, 3.6, 36.35, 0.6, 24.58, 2.75, 1.54, 1.4, 12.39, 0.8),
    2: (48.87, 5.56, 15.62, 15.03, 9.87, 2.3, 1.99, 3.27, 10.52, 16.44),
    3: (145.41, 6.49, 5.37, 39.5, 1.94, 2.95, 1.34, 1.4, 12.39, 26.62),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, -3.7087e-05, -9.063e-08, 1.50901e-09, 8.60362e-12),
    16: (0.0, 4.21568e-05, -3.28652e-08, 2.46762e-09, 5.11535e-12),
    28: (0.0, -4.90424e-05, -2.47272e-07, 3.25583e-09, 0.0),
    29: (0.0, -4.47195e-05, -1.49024e-07, 2.9348e-09, -9.51658e-12),
}  # fmt: skip


def rows(d5, d13, d18, d21, d24, d27, d29):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (98.04, 1.6, (1.91082, 35.3)),  # 1
        (49.07, 5.79, (1.497, 81.5)),
        (-423.769, 0.15, None),
        (45.509, 4.82, (1.59522, 67.7)),
        (332.437, d5, None),  # 5
        (86.952, 1.1, (1.95375, 32.3)),
        (13.484, 5.75, None),
        (-31.46, 0.8, (1.7725, 49.6)),
        (70.614, 0.15, None),
        (28.24, 4.95, (1.84666, 23.9)),  # 10
        (-32.556, 0.7, None),
        (-21.847, 0.85, (1.6968, 55.5)),
        (-120.0, d13, None),
        (INF, 0.7, None),  # 14: stop
        (13.204, 4.34, (1.58313, 59.4)),  # 15
        (-61.87, 0.99, None),
        (25.887, 1.13, (1.83481, 42.7)),
        (12.752, d18, None),
        (23.617, 0.6, (1.90366, 31.3)),
        (12.334, 3.07, (1.6968, 55.5)),  # 20
        (-186.31, d21, None),
        (-407.535, 3.18, (1.51633, 64.1)),
        (-11.485, 0.79, (2.00069, 25.5)),
        (-16.338, d24, None),
        (69.672, 1.63, (1.89286, 20.4)),  # 25
        (-69.673, 0.7, (1.74951, 35.3)),
        (15.57, d27, None),
        (-13.58, 1.8, (1.5316, 55.8)),
        (-20.993, d29, None),
        (-66.048, 2.96, (1.762, 40.1)),  # 30
        (-31.014, 10.65, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10215972B2/data-2")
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
