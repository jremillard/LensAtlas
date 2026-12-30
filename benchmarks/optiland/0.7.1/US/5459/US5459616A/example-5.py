"""Zoom lens, 6 elements, 39.33 to 67.55 mm, f/4.66 to 8. Optiland 0.7.1.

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

POSITIONS = {  # d9, d13
    1: (11.6382, 9.803922),
    2: (6.739, 22.742059),
    3: (3.0, 39.701341),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (6.41, 0.00011309, 1.3273e-06, -4.6037e-08, 7.8617e-10),
    10: (0.7454, 0.00010979, 5.131e-07, 1.7687e-08, -1.3947e-10),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (19.4392, 2.012, 1.6968),  # 1
        (39.7616, 1.268, None),
        (-26.9008, 1.2, 1.834),
        (58.0668, 3.518, None),
        (17.8053, 3.79, 1.56873),  # 5
        (-22.2958, 0.2, None),
        (-36.0747, 1.854, 1.49241),
        (-31.998, 0.8, None),
        (INF, d9, None),
        (-28.2264, 2.5, 1.49241),  # 10
        (-24.3908, 5.717, None),
        (-8.6864, 1.6, 1.72916),
        (-16.7013, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5459616A/example-5")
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
