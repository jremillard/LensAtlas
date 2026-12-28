"""US10663703B2/data-3: zoom lens, 19 elements, 28.9 to 67.9 mm, f/2.05 to 2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d33
    1: (28.9, 2.05, 36.82, 4.05, 16.65, 7.02, 19.59),
    2: (43.1, 2.05, 26.66, 17.08, 8.99, 3.24, 27.33),
    3: (67.9, 2.06, 17.67, 30.55, 2.27, 0.95, 36.75),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 5.87094e-06, -6.60397e-09, 2.25046e-11, -3.32596e-14, 1.93933e-17),
    7: (0.0, 1.55362e-06, 3.84593e-09, -1.18365e-11, 2.50498e-13, 0.0),
    13: (0.0, -1.96403e-06, -2.413e-09, -1.05968e-11, 4.08307e-14, -7.53278e-17),
    18: (0.0, 1.68146e-06, -2.03638e-09, -2.58497e-12, 4.10802e-15, -1.63495e-18),
    29: (0.0, -5.15686e-05, 4.02377e-08, 2.55176e-10, -9.82081e-13, 1.19282e-15),
    30: (0.0, -3.22839e-05, 8.43469e-08, 1.67857e-10, -7.61031e-13, 9.20995e-16),
}  # fmt: skip


def rows(d5, d13, d21, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (144.804, 2.0, (1.89286, 20.4)),  # 1
        (80.643, 6.11, (1.59522, 67.7)),
        (243.143, 0.15, None),
        (61.346, 6.87, (1.816, 46.6)),
        (171.031, d5, None),  # 5
        (203.092, 1.5, (1.76902, 49.3)),
        (20.812, 8.59, None),
        (-65.631, 0.9, (1.76385, 48.5)),
        (29.254, 7.34, (1.85478, 24.8)),
        (-61.569, 2.03, None),  # 10
        (-38.415, 5.32, (1.51742, 52.4)),
        (-20.148, 1.2, (1.883, 40.8)),
        (-59.537, d13, None),
        (INF, 0.3, None),  # 14: stop
        (57.714, 5.26, (1.7725, 49.6)),  # 15
        (INF, 0.15, None),
        (44.429, 9.55, (1.76902, 49.3)),
        (-96.171, 4.18, None),
        (-49.818, 1.5, (1.738, 32.3)),
        (26.242, 8.47, (1.497, 81.5)),  # 20
        (294.624, d21, None),
        (30.34, 7.83, (1.43875, 94.7)),
        (1266.545, 0.15, None),
        (43.31, 5.92, (1.59522, 67.7)),
        (-139.116, 0.29, None),  # 25
        (57.009, 4.62, (1.497, 81.5)),
        (-215.536, 1.0, (1.8061, 33.3)),
        (47.888, 4.31, None),
        (-1000.0, 3.0, (1.854, 40.4)),
        (82.837, 3.28, None),  # 30
        (-52.834, 1.2, (1.48749, 70.2)),
        (47.839, 6.17, (2.001, 29.1)),
        (-164.151, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10663703B2/data-3")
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
