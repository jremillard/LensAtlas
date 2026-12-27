"""US9557542B2/example-3: zoom lens, 11 elements, 14.6 to 100.45 mm, f/4.01 to 6.42. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d18, d22
    1: (14.6, 4.01, 42.0145, 0.5, 25.46, 3.41, 15.8),
    2: (23.58, 4.99, None, 1.0, 14.0, 4.12, 21.88),
    3: (38.19, 5.33, None, 7.91, 6.68, 5.67, 22.0),
    4: (61.84, 5.29, None, 17.09, 3.21, 5.07, 22.61),
    5: (100.45, 6.42, None, 20.9, 1.5, 2.4, 36.79),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, 5.8901e-05, -2.19487e-07, 5.14664e-10),
    8: (0.0, 7.65701e-06, 2.86534e-07, -1.20402e-09),
    9: (0.0, -8.96556e-05, 6.07946e-07, 0.0),
    10: (0.0, -4.04053e-05, 7.63189e-07, 0.0),
    14: (-0.625, 5.874e-05, 5.05523e-07, 1.14858e-08),
    15: (0.0, 1.88528e-04, -4.65834e-07, 0.0),
    18: (0.0, 4.50775e-05, 3.3349e-07, 0.0),
    21: (0.0, 2.57676e-06, 8.807e-08, 0.0),
    22: (0.0, -5e-05, -7e-08, 0.0),
}  # fmt: skip


def rows(d6, d12, d18, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (74.811, 1.1, (2.00069, 25.46)),  # 1
        (42.114, 0.1, None),
        (41.822, 4.69, (1.497, 81.61)),
        (-367.693, 0.1, None),
        (26.766, 3.77, (1.72916, 54.68)),  # 5
        (80.0, d6, None),
        (-174.338, 0.7, (1.864, 40.58)),
        (12.281, 6.54, None),
        (-18.021, 0.7, (1.864, 40.58)),
        (-179.626, 0.1, None),  # 10
        (39.689, 2.19, (1.95906, 17.47)),
        (-71.059, d12, None),
        (INF, 1.0, None),  # 13: stop
        (9.232, 3.49, (1.59201, 67.02)),
        (-69.21, 1.19, None),  # 15
        (79.46, 0.7, (1.883, 40.76)),
        (6.927, 4.47, (1.55332, 71.68)),
        (-13.308, d18, None),
        (-69.413, 0.7, (1.64, 60.08)),
        (10.866, 1.95, None),  # 20
        (14.0, 1.25, (1.52542, 55.78)),
        (22.894, d22, None),
        (INF, 2.66, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9557542B2/example-3")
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
