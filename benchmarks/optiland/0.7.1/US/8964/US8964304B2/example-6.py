"""US8964304B2/example-6: seven-element zoom with odd aspheres at four positions. Optiland 0.7.1."""

import json
import math

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876

POSITIONS = {  # focal length, F-number, half field, d3, d7, d12, d14
    1: (5.13, 3.5, 37.76, 1.34, 19.84, 5.96, 4.48),
    2: (8.9, 4.01, 24.58, 4.48, 10.32, 5.86, 7.07),
    3: (26.79, 5.09, 8.25, 17.49, 2.03, 7.44, 11.04),
    4: (49.41, 5.7, 4.46, 24.62, 0.4, 15.66, 6.05),
}

ASPHERES = {  # K, A3, A4, A5, A6, A8, A10, A12
    3: (5.45871, 0, 6.38273e-07, 0, 1.74801e-09, 0, 0, 0),
    4: (0, 0, 0, 0, 1.3514e-06, 8.36127e-10, 0, 0),
    5: (-0.50547, -3.87527e-05, -7.27741e-05, -2.11132e-07, 3.73182e-06, -2.45799e-07, 1.76529e-08, -3.51746e-10),
    7: (-0.0469102, 0, 1.74746e-05, 0, -5.42923e-09, -1.60151e-08, 0, 0),
    8: (-1.18954, 0, -7.91658e-06, 0, 6.32232e-06, 8.48089e-09, -1.47795e-06, 0),
    9: (0, 0, -2.93614e-04, 0, 5.36578e-05, -1.59915e-05, 0, 0),
    13: (0.718687, 0, -2.42564e-04, 0, 1.56748e-05, -1.10692e-06, 6.15634e-08, -1.35784e-09),
    14: (0, 0, -2.29158e-04, 0, 5.37351e-06, 0, 0, 0),
}  # fmt: skip


def rows(d3, d7, d12, d14):
    """(radius, thickness, (index, Abbe number) or None) for surfaces 1 to 16."""
    return [
        (28.262, 0.7, (1.84666, 23.9)),
        (16.844, 3.06, (1.804, 46.6)),
        (150.087, d3, None),
        (-40.484, 0.7, (1.864, 40.6)),
        (5.803, 1.83, None),
        (9.178, 1.31, (2.10205, 16.8)),
        (14.454, d7, None),
        (5.513, 1.16, (1.6779, 54.9)),
        (-46.36, 0.6, None),
        (INF, 0.6, None),
        (5.534, 0.5, (2.10205, 16.8)),
        (3.764, d12, None),
        (15.809, 1.35, (1.6935, 53.2)),
        (-422.956, d14, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.51, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8964304B2/example-6")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, a3, a4, a5, a6, a8, a10, a12 = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                # r^1 to r^12
                "coefficients": [0.0, 0.0, a3, a4, a5, a6, 0.0, a8, 0.0, a10, 0.0, a12],
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == 10,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {}
for name, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{name}"] = value(lens.paraxial.f2())
    # Cut after surface 14, the last curved one: the paraxial focus is the back focus in air.
    y, u = build(table[:14], focal / f_number, angle).paraxial.marginal_ray()
    out[f"bf_{name}"] = -value(y[-2]) / value(u[-2])
    if name == 1:
        lens.ray_tracer.set_aiming("robust")
        try:
            out["ih_1"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
        except ValueError:  # the aimer finds no chief ray through the stop center
            out["ih_1"] = math.nan
print(json.dumps(out))
