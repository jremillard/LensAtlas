"""Zoom lens, 16 elements, 18.2 to 195 mm, f/3.51 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.91  # no value depends on it

POSITIONS = {  # d5, d14, d24, d29
    1: (1.9, 35.73783, 5.34049, 38.999136),
    2: (38.09445, 12.72608, 2.10378, 69.38352),
    3: (66.25425, 2.0, 1.16996, 80.552785),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-98.0, 1.2581e-05, -4.4688e-08, 1.5674e-10, -2.7347e-13),
    25: (7.1667, -4.8119e-05, -6.1562e-08, -7.5557e-10, 0.0),
    26: (-2.1745, -8.7558e-06, -4.634e-08, -2.854e-10, -6.9848e-13),
}  # fmt: skip


def rows(d5, d14, d24, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (151.7612, 2.0, 1.811176),  # 1
        (64.9395, 9.1, 1.49782),
        (-357.5769, 0.1, None),
        (58.7451, 6.5, 1.49782),
        (363.3747, d5, None),  # 5
        (-807.3947, 0.2, 1.55389),
        (200.0, 1.2, 1.816),
        (16.0238, 6.2506, None),
        (-44.9207, 1.0, 1.816),
        (43.2189, 0.2, None),  # 10
        (33.5585, 5.0, 1.84666),
        (-51.1115, 0.9618, None),
        (-31.3843, 1.0, 1.816),
        (-63.4876, d14, None),
        (INF, 0.5, None),  # 15
        (24.2877, 2.952, 1.48749),
        (-134.1944, 3.2655, None),
        (20.8964, 5.0469, 1.49782),
        (-32.6565, 1.4, 1.85026),
        (100.9912, 2.6002, None),  # 20
        (-49.6482, 1.8194, 1.84666),
        (-24.7427, 0.5962, None),
        (-27.4165, 1.4, 1.816),
        (109.2337, d24, None),
        (42.6596, 4.1922, 1.583129),  # 25
        (-22.8314, 0.2, None),
        (-66.0651, 1.3369, 1.516798),
        (-46.6922, 1.4, 1.6668),
        (130.6179, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7253965B2/example-5")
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
print(json.dumps(out))
