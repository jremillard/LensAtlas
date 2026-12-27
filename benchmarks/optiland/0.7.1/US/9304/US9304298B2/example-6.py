"""US9304298B2/example-6: zoom lens, 10 elements, 3.82 to 18.35 mm, f/3.64 to 5.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d11, d12, d17, d19
    1: (3.82, 3.64, 45.17, 0.45, 9.52, 5.5, 2.4, 1.05),
    2: (8.37, 5.33, None, 4.04, 5.93, 1.73, 3.89, 3.33),
    3: (18.35, 5.83, None, 9.07, 0.9, 0.9, 4.8, 3.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.17729e-04, -7.82163e-07, 1.72488e-08, -5.79768e-10),
    6: (0.0, 2.00799e-04, -4.57801e-07, 2.98894e-11, 0.0),
    7: (0.0, -2.47459e-04, -8.37207e-06, -1.84912e-06, 8.11537e-08),
    8: (0.0, -7.21815e-04, 2.51719e-05, -1.13482e-05, 3.4361e-07),
    11: (0.0, -6.72712e-04, -2.17526e-05, 0.0, 0.0),
    13: (0.0, -4.2577e-04, -4.4644e-06, 0.0, 0.0),
    14: (0.0, 5.47621e-04, -3.96883e-06, 0.0, 0.0),
    20: (0.0, 5.4364e-04, -2.02382e-05, 5.45259e-07, 0.0),
    21: (0.0, 2.3639e-03, -5.96731e-05, 1.32792e-06, 0.0),
}  # fmt: skip


def rows(d6, d11, d12, d17, d19):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 0.5, (2.001, 29.13)),  # 1
        (10.044, 2.01, None),
        (INF, 8.1, (1.92286, 20.88)),
        (INF, 0.2, None),
        (12.083, 2.79, (1.61881, 63.85)),  # 5
        (-10.867, d6, None),
        (-20.57, 0.5, (1.85075, 40.16)),
        (4.688, 1.2, None),
        (23.358, 1.77, (1.84666, 23.78)),
        (-7.982, 0.5, (1.8061, 40.88)),  # 10
        (-49.61, d11, None),
        (INF, d12, None),  # 12: stop
        (6.353, 2.25, (1.61881, 63.85)),
        (-14.273, 2.6, None),
        (27.579, 0.5, (2.001, 29.13)),  # 15
        (4.1, 3.17, (1.51633, 64.14)),
        (-9.55, d17, None),
        (-12.193, 0.4, (1.8061, 40.92)),
        (7.703, d19, None),
        (10.352, 3.0, (1.53071, 55.69)),  # 20
        (-7.215, 1.98, None),
        (INF, 0.8, (1.51633, 64.14)),
        (INF, 0.93, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9304298B2/example-6")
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
