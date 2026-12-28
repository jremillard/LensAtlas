"""US8681432B2/example-5: zoom lens, 11 elements, 18.17 to 69.05 mm, f/2.89 to 5.94. Optiland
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
    1: (18.17, 2.89, 33.37, 0.64, 23.19, 14.33, 5.01),
    2: (35.17, 4.58, 20.85, 0.86, 9.02, 33.0, 2.29),
    3: (69.05, 5.94, 11.14, 13.29, 1.04, 47.9, 0.57),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (2658.91, -6.06688e-06, 9.24438e-09, 0.0, 0.0),
    7: (0.123928, -5.47083e-06, -1.95098e-08, -3.95102e-11, -2.01355e-13),
    12: (0.0477692, -1.02633e-05, -3.50577e-08, 1.34441e-09, -9.17781e-12),
    13: (187.915, 1.17325e-06, 3.353e-08, 0.0, 0.0),
    21: (2.82666, -4.344e-06, 3.26736e-08, -1.61341e-10, 3.97817e-13),
}  # fmt: skip


def rows(d5, d11, d19, d21):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (360.164, 1.9, (1.84666, 23.8)),  # 1
        (59.459, 3.47, (1.804, 46.6)),
        (2274.691, 0.17, None),
        (58.536, 2.99, (1.83481, 42.7)),
        (684.419, d5, None),  # 5
        (1430.577, 1.5, (1.854, 40.4)),
        (16.143, 6.0, None),
        (-57.825, 1.04, (1.6968, 55.5)),
        (86.303, 0.06, None),
        (27.276, 2.54, (1.94595, 18)),  # 10
        (72.732, d11, None),
        (17.984, 2.81, (1.854, 40.4)),
        (164.275, 0.14, None),
        (13.654, 4.31, (1.7725, 49.6)),
        (-538.461, 0.58, (1.80518, 25.5)),  # 15
        (8.813, 1.62, None),
        (-339.608, 2.19, (1.56907, 71.3)),
        (-37.219, 1.24, None),
        (INF, d19, None),  # 19: stop
        (70.52, 5.75, (1.55332, 71.7)),  # 20
        (-50.802, d21, None),
        (INF, 2.3, (1.51633, 64.1)),
        (INF, 1.47, None),
        (INF, 1.47, (1.51633, 64.1)),
        (INF, 0.35, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8681432B2/example-5")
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
