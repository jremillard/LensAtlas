"""US12800892B2/example-3: zoom lens, 18 elements, 15.45 to 27.17 mm, f/2.88 to 2.94. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d9, d11, d13, d19, d31, d33
    1: (15.45, 2.88, 49.36, 24.92, 5.11, 4.69, 6.56, 2.0, 10.54),
    2: (20.0, 2.88, 43.53, 12.85, 5.74, 4.06, 7.42, 7.27, 10.14),
    3: (27.17, 2.94, 37.44, 1.23, 7.42, 2.38, 5.94, 12.88, 14.33),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -1.51906e-05, 1.91375e-08, -2.94966e-10, 8.97817e-13, -1.34384e-15),
    30: (0.0, -1.45126e-04, 7.06611e-07, -2.79426e-09, 7.89144e-12, 1.23197e-15),
    31: (0.0, -8.48617e-05, 6.91573e-07, -1.40031e-09, -1.74538e-12, 1.19952e-14),
}  # fmt: skip


def rows(d9, d11, d13, d19, d31, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (95.821, 1.4, (1.95375, 32.3)),  # 1
        (24.913, 0.05, (1.53344, 52.7)),
        (20.931, 6.56, None),
        (72.105, 1.2, (1.48749, 70.2)),
        (21.713, 8.96, None),  # 5
        (-48.789, 1.1, (1.497, 81.7)),
        (41.515, 0.44, None),
        (37.589, 6.19, (1.90043, 37.4)),
        (-93.472, d9, None),
        (56.409, 2.01, (1.90043, 37.4)),  # 10
        (762.938, d11, None),
        (-29.371, 0.85, (1.804, 46.5)),
        (-1412.49, d13, None),
        (INF, 0.32, None),  # 14: stop
        (46.742, 5.41, (1.497, 81.7)),  # 15
        (-27.837, 0.15, None),
        (65.203, 6.69, (1.497, 81.7)),
        (-18.965, 0.95, (1.83481, 42.7)),
        (-69.379, d19, None),
        (-74.743, 1.89, (1.90366, 31.3)),  # 20
        (-33.041, 0.9, (1.6134, 44.3)),
        (151.062, 1.42, None),
        (40.382, 1.82, (1.497, 81.7)),
        (67.668, 0.25, None),
        (32.853, 6.24, (1.497, 81.7)),  # 25
        (-39.046, 0.25, None),
        (27.936, 7.63, (1.497, 81.7)),
        (-24.955, 1.0, (1.83481, 42.7)),
        (28.187, 4.54, None),
        (-48.034, 1.7, (1.58313, 59.4)),  # 30
        (-500.0, d31, None),
        (-276.116, 8.07, (1.48749, 70.2)),
        (-28.078, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12800892B2/example-3")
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
