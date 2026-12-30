"""Zoom lens, 8 elements, 25.2 to 66.5 mm, f/4.1 to 7.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d12, d16
    1: (2.7071, 2.8164, 9.1567, 7.397072),
    2: (5.9253, 1.7739, 5.6792, 17.841575),
    3: (9.2335, 1.1459, 4.0139, 26.551913),
    4: (14.6653, 0.5125, 2.7371, 36.687514),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -8.655e-05, 1.8608e-06, -8.357e-08, 1.2265e-09),
    12: (4.2908, 0.00019201, 1.8515e-06, -1.1336e-08, 3.3262e-10),
    13: (-1.2248, 0.00012619, 1.4326e-06, -1.9855e-08, -3.3942e-11),
    14: (0.0, 5.1695e-05, 1.6501e-06, -3.3607e-10, -1.9424e-10),
}  # fmt: skip


def rows(d4, d8, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-134.8633, 0.9, 1.84666),  # 1
        (217.7687, 0.1, None),
        (30.9343, 2.1, 1.51823),
        (-286.2467, d4, None),
        (-21.1047, 0.8, 1.7433),  # 5
        (16.5428, 0.3, None),
        (12.5094, 1.5, 1.76182),
        (21.4485, d8, None),
        (INF, 0.85, None),
        (13.692, 1.5, 1.92286),  # 10
        (9.0803, 4.2, 1.7433),
        (-19.8642, d12, None),
        (-47.3887, 3.5, 1.68893),
        (-22.3994, 3.65, None),
        (-9.9448, 1.0, 1.8042),  # 15
        (-60.3571, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6480341B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
