"""US10295802B2/example-6: zoom lens, 13 elements, 3.88 to 54.911 mm, f/1.53 to 3.62. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d17, d19, d26
    1: (3.88, 1.535, 47.1, 0.652, 39.284, 24.209, 1.8, 3.3, 3.502108),
    2: (13.9, 2.448, None, 21.73, 18.206, 8.359, 6.158, 14.792, 3.503722),
    3: (54.911, 3.615, None, 38.666, 1.27, 1.2, 18.49, 9.619, 3.504938),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 2.4982e-04, -6.3097e-06, 7.4826e-08, -4.8887e-10, 1.309e-12),
    9: (0.0, 1.1296e-04, -6.5158e-06, 7.8796e-08, -5.1308e-10, 1.3875e-12),
    13: (0.0, -1.3869e-05, 3.6314e-08, -1.0447e-09, 1.2984e-11, -1.9446e-13),
    14: (0.0, 1.5375e-05, -1.8471e-08, 7.7633e-10, -1.957e-11, -4.4054e-14),
    18: (0.0, 3.8084e-04, -1.1061e-05, 1.5509e-07, -5.1645e-10, -8.3679e-12),
    19: (0.0, 3.7263e-04, -1.0803e-05, 4.6473e-08, 2.7164e-09, -4.6246e-11),
    20: (0.0, -8.0337e-06, -9.6749e-07, -3.495e-08, 1.1473e-09, -1.674e-11),
    21: (0.0, 2.2738e-04, -4.8854e-06, 8.1344e-08, -1.0966e-09, 8.6599e-13),
}  # fmt: skip


def rows(d5, d11, d12, d17, d19, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (172.259, 1.4, (1.8, 29.84)),  # 1
        (34.197, 8.7, (1.497, 81.54)),
        (1460.498, 0.142, None),
        (44.219, 5.35, (1.883, 40.76)),
        (512.943, d5, None),  # 5
        (2423.461, 0.8, (1.755, 52.32)),
        (10.943, 6.466, None),
        (-60.609, 0.8, (1.85135, 40.1)),
        (15.318, 3.626, None),
        (46.981, 2.85, (2.00069, 25.46)),  # 10
        (-60.777, d11, None),
        (INF, d12, None),  # 12: stop
        (17.473, 4.255, (1.8061, 40.88)),
        (5183.259, 4.168, None),
        (24.073, 1.156, (1.85478, 24.8)),  # 15
        (9.05, 5.689, (1.497, 81.54)),
        (-38.695, d17, None),
        (-39.794, 1.38, (1.51633, 64.14)),
        (10.215, d19, None),
        (10.888, 5.0, (1.59201, 67.02)),  # 20
        (-34.693, 0.7, None),
        (84.518, 0.679, (1.91082, 35.25)),
        (8.6, 5.937, (1.59282, 68.63)),
        (-17.0, 1.223, None),
        (INF, 0.3, (1.51633, 64.14)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10295802B2/example-6")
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
