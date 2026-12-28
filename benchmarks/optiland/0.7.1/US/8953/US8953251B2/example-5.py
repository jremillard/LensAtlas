"""US8953251B2/example-5: zoom lens, 12 elements, 5.16 to 68.01 mm, f/3.5 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d22, d24, d26
    1: (5.16, 3.5, 33.18, 0.52, 5.57, 17.86, 3.13, 8.86, 5.63),
    2: (11.56, 4.68, 18.53, 3.74, 4.04, 7.16, 13.83, 7.97, 6.51),
    3: (68.01, 5.77, 3.26, 17.8, 0.74, 2.05, 18.94, 10.84, 3.64),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.075215, -3.93686e-05, 8.95884e-06, -6.16794e-07, 2.30798e-08),
    15: (0.0862579, -2.06264e-04, -2.03365e-06, -2.51572e-07, 1.20108e-10),
    16: (0.0, -5.65666e-05, 1.02907e-06, -6.23153e-07, 1.47642e-08),
    19: (0.0, 2.26845e-04, 1.29837e-05, -6.9495e-07, 4.57693e-08),
}  # fmt: skip


def rows(d5, d11, d13, d22, d24, d26):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (37.309, 0.88, (1.84666, 23.9)),  # 1
        (20.147, 4.38, (1.48749, 70.2)),
        (380.756, 0.06, None),
        (21.774, 2.63, (1.7725, 49.6)),
        (113.71, d5, None),  # 5
        (127.756, 0.88, (1.85135, 40.1)),
        (5.971, 3.25, None),
        (-14.727, 0.5, (1.883, 40.8)),
        (18.733, 0.19, None),
        (13.172, 1.88, (1.95906, 17.5)),  # 10
        (-127.366, d11, None),
        (INF, 8.13, (1.834, 37.2)),
        (INF, d13, None),
        (INF, 0.13, None),  # 14: stop
        (8.21, 2.38, (1.76802, 49.2)),  # 15
        (155.976, 0.19, None),
        (10.276, 0.63, (1.90366, 31.3)),
        (6.106, 1.75, None),
        (-210.706, 3.25, (1.58313, 59.4)),
        (-4.782, 0.5, (1.834, 37.2)),  # 20
        (-10.679, 0.75, None),
        (INF, d22, None),
        (-51.132, 0.5, (1.883, 40.8)),
        (-624.457, d24, None),
        (16.874, 2.63, (1.48749, 70.2)),  # 25
        (-34.455, d26, None),
        (INF, 0.38, (1.51633, 64.1)),
        (INF, 1.63, None),
        (INF, 0.63, (1.51633, 64.1)),
        (INF, 0.5, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8953251B2/example-5")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
