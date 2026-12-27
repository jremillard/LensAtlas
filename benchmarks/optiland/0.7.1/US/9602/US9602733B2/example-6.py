"""US9602733B2/example-6: zoom lens, 10 elements, 14.35 to 40.93 mm, f/3.64 to 5.83. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17
    1: (14.35, 3.64, 41.67, 16.83, 2.99, 4.0),
    2: (24.23, 4.45, None, 6.03, 7.64, 5.5),
    3: (40.93, 5.83, None, 0.6, 11.74, 13.48),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 5.23377e-05, 3.591e-07, -1.91143e-09),
    4: (0.0, 7.7719e-05, 5.43566e-07, -7.39929e-10),
    7: (0.0, -6.35797e-05, -5.04553e-07, -7.00706e-09),
    11: (0.0, -1.13191e-04, -8.65089e-07, -1.61655e-08),
    17: (0.0, 7.55801e-05, -1.73442e-06, 0.0),
    19: (0.0, -3.39094e-06, -1.80999e-08, 9.58656e-11),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (25.16, 0.8, (1.883, 40.76)),  # 1
        (12.826, 3.5, None),
        (-41.836, 0.5, (1.854, 40.39)),
        (35.413, 0.2, None),
        (15.85, 1.5, (1.94595, 17.98)),  # 5
        (30.145, d6, None),
        (8.576, 3.0, (1.76802, 49.24)),
        (15.269, 0.6, (1.8081, 22.76)),
        (9.258, 2.0, None),
        (INF, 1.0, None),  # 10: stop
        (18.095, 2.0, (1.76802, 49.24)),
        (-14.664, 0.4, (1.8081, 22.76)),
        (-34.251, 0.6, None),
        (48.56, 1.2, (1.7725, 49.6)),
        (47.809, d15, None),  # 15
        (29.318, 0.4, (1.58313, 59.38)),
        (11.178, d17, None),
        (-23.49, 2.8, (1.76802, 49.24)),
        (-15.539, 12.0, None),
        (INF, 3.0, (1.51633, 64.14)),  # 20
        (INF, 0.65, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9602733B2/example-6")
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
