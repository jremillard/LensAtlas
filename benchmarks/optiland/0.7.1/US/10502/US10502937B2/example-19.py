"""US10502937B2/example-19: zoom lens, 12 elements, 3.95 to 58.01 mm, f/1.63 to 3.52. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d13, d18, d20
    1: (3.95, 1.63, 44.175, 0.6, 45.34, 12.89, 1.85, 7.52),
    2: (15.13, 2.55, None, 27.08, 18.85, 5.1, 5.45, 11.71),
    3: (58.01, 3.52, None, 44.67, 1.27, 1.2, 13.51, 7.55),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 7.639e-05, -6.59696e-07, 1.82009e-09),
    9: (0.0, -6.09643e-05, -5.94685e-07, 2.45748e-09),
    14: (0.0, -1.95196e-05, 0.0, 0.0),
    15: (0.0, 3.07519e-05, 0.0, 0.0),
    19: (0.0, 5.7095e-05, 0.0, 0.0),
    20: (0.0, 5.6037e-05, 0.0, 0.0),
    21: (0.0, 4.09049e-05, 1.0863e-06, 0.0),
    22: (0.0, 4.67965e-04, -2.27356e-06, 0.0),
}  # fmt: skip


def rows(d5, d12, d13, d18, d20):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (78.214, 1.6, (2.001, 29.13)),  # 1
        (41.631, 9.7, (1.58313, 59.38)),
        (311.597, 0.25, None),
        (44.015, 6.2, (1.72916, 54.68)),
        (175.043, d5, None),  # 5
        (180.669, 1.0, (1.7725, 49.6)),
        (10.084, 6.65, None),
        (-22.237, 0.8, (1.861, 37.1)),
        (15.411, 2.19, None),
        (59.435, 1.0, (1.8515, 40.78)),  # 10
        (17.312, 5.55, (2.001, 29.13)),
        (-33.745, d12, None),
        (INF, d13, None),  # 13: stop
        (15.942, 4.4, (1.7432, 49.34)),
        (-57.763, 4.5, None),  # 15
        (39.599, 1.0, (1.85478, 24.8)),
        (8.583, 4.5, (1.497, 81.54)),
        (-37.64, d18, None),
        (-35.253, 1.0, (1.53071, 55.69)),
        (16.567, d20, None),  # 20
        (10.542, 4.98, (1.53071, 55.69)),
        (-18.462, 1.9, None),
        (INF, 1.66, (1.51633, 64.14)),
        (INF, 1.1, None),
        (INF, 0.5, (1.51633, 64.14)),  # 25
        (INF, 0.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10502937B2/example-19")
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
