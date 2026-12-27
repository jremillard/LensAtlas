"""US10656399B2/example-3: zoom lens, 22 elements, 4.85 to 173.44 mm, f/1.58 to 3.93. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20

POSITIONS = {  # focal length, F-number, half field, d10, d19, d27, d32
    1: (4.85, 1.58, 33.045, 0.6, 48.36, 20.69, 6.63),
    2: (28.43, 2.75, None, 33.33, 15.62, 10.83, 16.48),
    3: (173.44, 3.93, None, 47.72, 1.23, 23.74, 3.58),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 3.47269e-05, -2.00109e-07, 3.97844e-10),
    21: (0.0, -1.53766e-05, 9.66591e-09, 0.0),
    22: (0.0, 3.31032e-05, 3.04919e-08, 0.0),
}  # fmt: skip


def rows(d10, d19, d27, d32):
    """Surfaces 1 to 40: radius, thickness, (index, Abbe number)."""
    return [
        (277.846, 1.46, (1.7859, 44.2)),  # 1
        (82.632, 9.25, (1.43875, 94.93)),
        (-347.885, 0.2, None),
        (131.947, 1.0, (1.741, 52.64)),
        (62.076, 9.63, (1.43875, 94.93)),  # 5
        (-875.388, 0.1, None),
        (59.692, 6.93, (1.43875, 94.93)),
        (1028.236, 0.1, None),
        (43.728, 5.57, (1.43875, 94.93)),
        (154.196, d10, None),  # 10
        (916.021, 1.1, (1.75501, 51.16)),
        (8.116, 4.43, None),
        (-17.561, 0.52, (1.72916, 54.68)),
        (29.316, 0.2, None),
        (19.601, 2.4, (1.85478, 24.8)),  # 15
        (-68.006, 0.88, None),
        (-21.262, 0.5, (1.43875, 94.93)),
        (-80.0, 1.2, (1.834, 37.16)),
        (-53.703, d19, None),
        (INF, 1.1, None),  # 20: stop
        (25.879, 5.0, (1.497, 81.54)),
        (-52.192, 0.2, None),
        (116.915, 0.7, (1.7725, 49.6)),
        (55.851, 4.3, (1.43875, 94.93)),
        (-23.726, 0.2, None),  # 25
        (-237.208, 0.6, (1.72916, 54.68)),
        (29.828, d27, None),
        (30.623, 3.5, (1.43875, 94.93)),
        (-27.129, 0.1, None),
        (20.645, 3.15, (1.43875, 94.93)),  # 30
        (-37.135, 0.6, (1.8044, 39.59)),
        (120.0, d32, None),
        (26.106, 0.7, (1.816, 46.62)),
        (7.055, 3.39, (1.53172, 48.84)),
        (-88.316, 0.8, None),  # 35
        (13.78, 0.8, (1.72916, 54.68)),
        (7.2, 2.5, (1.43875, 94.93)),
        (38.667, 3.5, None),
        (INF, 2.12, (1.51633, 64.14)),
        (INF, 0.4, None),  # 40
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10656399B2/example-3")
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
