"""US8014079B2/table-11: zoom lens, 9 elements, 4.658 to 34.934 mm, f/3.4 to 6.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d15, d17, d19
    1: (4.658, 3.39823, 41.299, 0.33, 11.419, 4.7279, 4.0539, 0.516017),
    2: (12.7581, 5.03777, None, 5.6409, 4.845, 11.9031, 3.8518, 0.561773),
    3: (34.9342, 6.09979, None, 13.0, 0.89, 16.5706, 3.6294, 0.60129),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -1.66197e-06, 1.18447e-06, -5.02553e-08, 1.07772e-09, -1.09341e-11, 3.78052e-14),
    5: (0.0, -4.176e-04, -2.66984e-05, 6.86983e-06, -1.12718e-06, 7.40629e-08, -2.01494e-09),
    11: (0.0, -8.97952e-04, 3.92079e-05, -1.95984e-05, 5.00932e-06, -1.50902e-08, -6.09931e-08),
    12: (0.0, 1.25409e-03, 1.63953e-04, -6.6971e-05, 1.81836e-05, -1.60412e-06, 1.17236e-08),
    16: (0.0, 3.11792e-04, -3.13905e-05, 3.12763e-06, -8.84964e-08, 0.0, 0.0),
    17: (0.0, 4.61277e-04, -5.47272e-05, 4.1027e-06, -1.06668e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (17.8069, 0.65, (1.84666, 23.8)),  # 1
        (12.0234, 2.8972, (1.68863, 52.8)),
        (-490.5877, d3, None),
        (-568.8898, 0.3, (1.8047, 41)),
        (4.5767, 2.7224, None),  # 5
        (-14.0098, 0.3, (1.816, 46.6)),
        (57.2828, 0.2358, None),
        (14.1631, 0.9594, (1.94595, 18)),
        (-238.7693, d9, None),
        (INF, 0.3, None),  # 10: stop
        (4.5405, 2.5087, (1.51845, 70)),
        (-12.4241, 0.0964, None),
        (5.2588, 0.7915, (1.6172, 54.1)),
        (7.9135, 0.4, (1.84666, 23.8)),
        (3.4514, d15, None),  # 15
        (19.391, 1.4405, (1.51845, 70)),
        (-25.1469, d17, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8014079B2/table-11")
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
