"""Zoom lens, 6 elements, 38 to 105 mm, f/4.6 to 9.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (14.369, 8.43283),
    2: (7.029, 30.964317),
    3: (2.623, 68.333883),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00011667, -5.2323e-07, -1.0053e-08, 8.5837e-11),
    7: (0.0, -2.1508e-05, 1.0243e-07, -7.1735e-09, 4.6595e-11),
    9: (0.0, 7.5364e-05, 1.3007e-06, -1.2154e-08, 1.0334e-10),
    10: (0.0, 2.1055e-05, 1.3327e-06, -1.7772e-08, 1.5466e-10),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (47.0, 2.0, 1.49241),  # 1
        (47.0, 1.9, None),
        (-70.156, 3.7, 1.834),
        (30.272, 6.5, 1.56873),
        (-13.807, 0.5, None),  # 5
        (58.868, 2.0, 1.49241),
        (-246.211, 1.0, None),
        (INF, d8, None),
        (-101.481, 3.0, 1.58423),
        (-37.581, 4.5, None),  # 10
        (-11.168, 1.8, 1.72916),
        (-56.71, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5666233A/example-3")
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
