"""US8587876B2/example-5: zoom lens, 7 elements, 5.08 to 24.89 mm, f/3.53 to 7.12. Optiland 0.7.1.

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
    1: (5.08, 3.53, 39.715, 11.29, 0.88, 4.11),
    2: (10.7, 6.52, None, 6.49, 15.36, 1.66),
    3: (24.89, 7.12, None, 0.17, 33.63, 0.18),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -2.63657e-04, 1.77497e-05, -1.81542e-07),
    2: (-1.425, -6.38603e-04, 2.69705e-05, 1.09615e-07),
    5: (0.0, -4.8645e-05, 1.37828e-05, 2.19119e-07),
    6: (0.0, -1.25722e-05, 1.01429e-05, 4.24691e-07),
    8: (0.0, -1.98072e-04, -9.73181e-07, 0.0),
    9: (0.0, 3.50148e-04, 0.0, 0.0),
    14: (0.0, 6.32017e-04, -1.49821e-06, 0.0),
    15: (0.0, -7.22139e-04, 2.07229e-05, 0.0),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (-18.216, 1.07, (1.73077, 40.51)),  # 1
        (8.915, 1.79, None),
        (INF, 7.0, (1.883, 40.8)),
        (INF, 0.3, None),
        (28.919, 1.76, (1.92286, 20.88)),  # 5
        (-513.186, d6, None),
        (INF, 0.7, None),  # 7: stop
        (6.418, 2.35, (1.4971, 81.56)),
        (-40.841, 0.11, None),
        (6.321, 3.06, (1.55332, 71.68)),  # 10
        (16.806, 0.4, (1.8, 29.84)),
        (3.917, d12, None),
        (12.842, 2.84, (1.4971, 81.56)),
        (-9.729, d14, None),
        (-20.0, 0.61, (1.5311, 55.91)),  # 15
        (-20.0, 0.35, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.2, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8587876B2/example-5")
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
