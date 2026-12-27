"""US8212913B2/table-1: zoom lens, 12 elements, 4.753 to 82.497 mm, f/2.92 to 4.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d18, d21
    1: (4.7534, 2.92069, 38.5536, 0.6, 29.4567, 7.529, 4.9408),
    2: (33.0021, 3.3675, None, 25.2043, 3.5367, 7.2346, 11.1907),
    3: (82.4966, 4.53189, None, 31.3189, 2.1, 21.4185, 2.7891),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 5.16837e-04, -1.16027e-05, 8.19383e-08, -2.99586e-10),
    9: (0.0, 4.51155e-04, -1.23854e-05, 5.73288e-08, 3.35789e-10),
    16: (0.0, -3.72625e-04, -6.48765e-07, -6.94633e-07, 2.0991e-08),
    19: (0.0, -1.42065e-05, 1.20467e-06, -1.00763e-08, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (46.64325, 1.0, (1.84666, 23.8)),  # 1
        (31.58521, 5.261, (1.497, 81.6)),
        (-1061.17596, 0.15, None),
        (29.08415, 3.1209, (1.62299, 58.1)),
        (72.43838, d5, None),  # 5
        (59.37976, 0.7, (1.883, 40.8)),
        (7.29817, 4.3028, None),
        (-21.73416, 0.55, (1.66547, 55.2)),
        (21.59312, 0.8334, None),
        (16.27273, 2.0, (1.847, 23.8)),  # 10
        (-94.63452, 0.55, (1.67839, 56.4)),
        (150.58846, d12, None),
        (INF, 0.9625, None),  # 13: stop
        (8.63264, 1.7591, (1.6968, 55.5)),
        (79.68736, 2.5038, None),  # 15
        (10.86684, 1.4576, (1.66547, 55.2)),
        (-34.20392, 0.4492, (1.71736, 29.5)),
        (7.0686, d18, None),
        (14.22294, 2.8874, (1.60602, 57.4)),
        (-10.4912, 0.5498, (1.68893, 31.2)),  # 20
        (-38.38846, d21, None),
        (INF, 1.466, (1.5168, 64.2)),
        (INF, 0.87, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8212913B2/table-1")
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
