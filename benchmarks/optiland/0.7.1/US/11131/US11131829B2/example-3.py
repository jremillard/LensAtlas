"""US11131829B2/example-3: zoom lens, 18 elements, 18.51 to 130.98 mm, f/3.59 to 5.88. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d24, d26, d33
    1: (18.51, 3.59, 36.43, 0.9, 19.43, 6.96, 2.12, 10.99),
    2: (49.01, 4.82, 15.57, 18.66, 6.56, 4.24, 4.84, 24.52),
    3: (130.98, 5.88, 5.95, 37.59, 1.0, 7.88, 1.2, 36.57),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.56125e-05, -1.46077e-08, -1.5975e-11, 1.28902e-12),
    15: (-1.6765, 2.51019e-05, -6.26491e-09, 2.85233e-09, -4.01479e-12),
    16: (0.0, 2.33556e-05, 4.78258e-08, 2.75332e-09, -9.18626e-12),
    19: (0.0, -1.851e-05, 6.63887e-08, 4.47635e-10, -2.00277e-11),
    28: (0.0, -5.66498e-06, -6.0917e-08, -6.80892e-10, 1.28188e-11),
}  # fmt: skip


def rows(d5, d13, d24, d26, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (98.939, 1.5, (1.95375, 32.3)),  # 1
        (46.353, 6.35, (1.497, 81.5)),
        (-551.56, 0.15, None),
        (43.233, 5.25, (1.6779, 55.3)),
        (262.773, d5, None),  # 5
        (121.432, 1.4, (1.8322, 40.1)),
        (12.254, 5.23, None),
        (-22.152, 1.0, (1.804, 46.6)),
        (44.415, 0.15, None),
        (28.967, 4.49, (1.85478, 24.8)),  # 10
        (-26.212, 1.67, None),
        (-14.622, 0.9, (1.8515, 40.8)),
        (-24.092, d13, None),
        (INF, 1.0, None),  # 14: stop
        (16.202, 3.63, (1.58313, 59.4)),  # 15
        (-54.661, 4.17, None),
        (75.897, 0.8, (1.713, 53.9)),
        (19.749, 1.37, None),
        (26.914, 3.26, (1.58313, 59.4)),
        (-16.128, 0.8, (1.72047, 34.7)),  # 20
        (-36.429, 1.2, None),
        (-80.39, 0.8, (1.91082, 35.3)),
        (16.013, 3.46, (1.51823, 58.9)),
        (-17.976, d24, None),
        (16.502, 2.74, (1.497, 81.5)),  # 25
        (47.769, d26, None),
        (40.684, 1.0, (1.76802, 49.2)),
        (14.03, 3.41, None),
        (-29.288, 3.38, (1.64769, 33.8)),
        (-12.345, 0.8, (1.7725, 49.6)),  # 30
        (-71.547, 0.22, None),
        (30.475, 3.8, (1.5927, 35.3)),
        (-27143.757, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11131829B2/example-3")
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
