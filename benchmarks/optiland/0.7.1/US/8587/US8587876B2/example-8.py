"""US8587876B2/example-8: zoom lens, 7 elements, 4.93 to 18.55 mm, f/3.5 to 6.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14
    1: (4.93, 3.5, 44.375, 11.82, 1.61, 3.03),
    2: (10.45, 5.95, None, 4.17, 13.08, 1.65),
    3: (18.55, 6.99, None, 0.4, 24.07, 0.42),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 2.07313e-03, -3.15508e-05, 3.1668e-07),
    2: (3.578, 8.36072e-04, 2.19679e-05, -8.04809e-07),
    5: (0.0, -8.89903e-04, 2.56386e-05, 0.0),
    6: (0.0, -7.55491e-04, 1.73458e-05, 0.0),
    8: (0.0, -5.31694e-04, -5.99689e-07, 0.0),
    9: (0.0, 4.86196e-04, 0.0, 0.0),
    14: (0.0, 4.43386e-04, -2.67304e-06, 0.0),
    15: (0.0, -3.08363e-04, 4.65425e-06, 0.0),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (-7.831, 0.95, (1.5311, 55.91)),  # 1
        (12.001, 1.92, None),
        (INF, 7.0, (1.883, 40.8)),
        (INF, 0.3, None),
        (-287.847, 1.51, (1.63493, 23.9)),  # 5
        (-23.89, d6, None),
        (INF, 0.7, None),  # 7: stop
        (6.094, 2.45, (1.58313, 59.46)),
        (-13.769, 0.1, None),
        (18.727, 3.22, (1.72, 46.02)),  # 10
        (-11.693, 0.52, (1.8, 29.84)),
        (4.561, d12, None),
        (13.324, 3.33, (1.51633, 64.06)),
        (-10.02, d14, None),
        (-12.56, 0.6, (1.5311, 55.91)),  # 15
        (-12.973, 0.35, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8587876B2/example-8")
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
