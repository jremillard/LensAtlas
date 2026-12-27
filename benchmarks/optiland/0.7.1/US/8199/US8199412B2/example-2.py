"""US8199412B2/example-2: zoom lens, 11 elements, 5.13 to 24.41 mm, f/4 to 5.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d7, d12, d13, d21, d23
    1: (5.13, 4.0, 37.66, 1.07, 7.82, 9.33, 2.41, 3.08),
    2: (6.98, 4.64, None, 2.6, 6.29, 7.76, 4.15, 2.9),
    3: (10.69, 5.42, None, 5.02, 3.88, 6.02, 5.56, 3.23),
    4: (16.97, 4.71, None, 7.09, 1.78, 3.73, 8.04, 3.05),
    5: (24.41, 5.98, None, 8.11, 0.79, 0.79, 10.38, 3.65),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.22163e-05, -2.34407e-07, -4.06884e-08, -2.99503e-11),
    6: (0.14, 1.4627e-04, -6.27948e-07, -2.03499e-08, -1.52656e-10),
    8: (0.0, -1.88973e-04, -6.18139e-06, 1.82271e-06, -9.11203e-08),
    9: (0.0, -4.30157e-04, 4.38462e-06, 1.43704e-06, -1.22668e-07),
    14: (0.0, -4.86418e-04, 7.93842e-07, -4.63155e-08, -8.65107e-10),
    15: (0.0, 1.90414e-04, 2.21763e-06, 1.49314e-08, 0.0),
    22: (0.0, 8.40704e-05, 1.56758e-05, -3.92428e-06, 1.49197e-07),
    23: (0.0, 2.40464e-04, -3.02607e-06, -3.51649e-06, 1.51937e-07),
}  # fmt: skip


def rows(d7, d12, d13, d21, d23):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (45.367, 0.7, (2.00069, 25.46)),  # 1
        (10.211, 2.62, None),
        (INF, 8.15, (1.84666, 23.78)),
        (INF, 0.2, None),
        (18.133, 2.75, (1.6935, 53.21)),  # 5
        (-12.328, -0.5, None),
        (INF, d7, None),
        (-13.044, 0.7, (1.8061, 40.92)),
        (27.069, 0.61, None),
        (-25.28, 1.72, (1.92286, 20.88)),  # 10
        (-8.311, 0.48, (1.816, 46.62)),
        (45349.404, d12, None),
        (INF, d13, None),  # 13: stop
        (7.124, 2.82, (1.497, 81.54)),
        (-12.115, 0.2, None),  # 15
        (15.022, 3.68, (1.497, 81.54)),
        (-11.056, 0.5, (1.72916, 54.68)),
        (39.806, 0.59, None),
        (9.681, 0.5, (2.00069, 25.46)),
        (4.151, 1.96, (1.58913, 61.14)),  # 20
        (5.15, d21, None),
        (13.625, 1.89, (1.53071, 55.6)),
        (-58.989, d23, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),  # 25
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8199412B2/example-2")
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
