"""US8842209B2/embodiment-3: zoom lens, 17 elements, 12.419 to 115.761 mm, f/4.15 to 5.8. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d15, d23, d26, d29
    1: (12.4192, 4.15023, 40.6954, 0.7, 45.8266, 5.9204, 1.6, 5.0, 14.623738),
    2: (37.9175, 5.00038, None, 28.5768, 17.9487, 3.3289, 3.6925, 5.5001, 14.699967),
    3: (115.7607, 5.8009, None, 45.5318, 1.0, 0.7, 6.3152, 5.5, 14.661964),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.53879e-05, -4.94253e-08, 6.31789e-11, -3.17786e-14),
    18: (0.0, -5.85706e-05, -5.1521e-07, 1.15313e-10, 2.1503e-12),
    21: (0.0, -7.03965e-05, -1.21965e-08, 2.44293e-09, -3.68148e-11),
    26: (0.0, -9.95332e-05, -1.55656e-06, -1.76744e-08, -1.24241e-11),
    27: (0.0, 5.80979e-05, -1.31866e-07, 4.93873e-10, 4.16431e-13),
}  # fmt: skip


def rows(d5, d12, d15, d23, d26, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (104.0364, 1.5, (1.84666, 23.8)),  # 1
        (56.0998, 14.9879, (1.497, 81.6)),
        (13731.5347, 0.2, None),
        (50.7772, 7.4176, (1.8042, 46.5)),
        (131.199, d5, None),  # 5
        (148.227, 0.1, (1.51358, 51.6)),
        (83.3534, 1.0, (1.91082, 35.2)),
        (12.995, 8.4426, None),
        (-26.5343, 0.6, (1.883, 40.8)),
        (82.1815, 0.2, None),  # 10
        (44.8596, 3.0525, (1.95906, 17.5)),
        (-92.3071, d12, None),
        (INF, 1.8899, None),  # 13: stop
        (228.5942, 0.8182, (1.92286, 20.9)),
        (-3457.8162, d15, None),  # 15
        (14.8991, 6.1415, (1.51823, 59)),
        (-40.329, 0.2, None),
        (42.6006, 1.7078, (1.58313, 59.5)),
        (-42.641, 0.55, (1.91082, 35.2)),
        (31.1449, 1.3, None),  # 20
        (20.2489, 4.4287, (1.58913, 61.3)),
        (-12.3842, 0.5, (1.84666, 23.8)),
        (-18.001, d23, None),
        (-52.0255, 2.2392, (1.92286, 20.9)),
        (-11.7271, 0.8, (1.88202, 37.2)),  # 25
        (9.0137, d26, None),
        (19.73, 19.1881, (1.58332, 59.1)),
        (-10.742, 0.7, (2.001, 29.1)),
        (-22.0496, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8842209B2/embodiment-3")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
