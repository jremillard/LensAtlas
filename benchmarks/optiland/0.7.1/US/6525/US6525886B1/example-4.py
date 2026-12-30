"""Zoom lens of three lenses for a simple film camera, f = 35.7 to 68.6 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d7
    1: (13.384, 12.45),
    2: (8.023, 30.65),
    3: (5.234, 48.83),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -2.12562e-05, 4.122822e-07, 5.597426e-09, -1.732179e-10, 2.185771e-12, -1.314e-14),
    2: (0.0, 4.282486e-06, 5.55882e-07, 4.125799e-09, 1.755683e-10, -7.224068e-12, 4.904076e-14),
}  # fmt: skip


def rows(d5, d7):
    """Surfaces 1 to 7: radius, thickness, index."""
    return [
        (-110.5754345615, 3.32, 1.595),  # 1
        (-111.0691516538, 7.95, None),
        (INF, 3.728, None),
        (46.1515, 8.261, 1.5183),
        (-15.7064, d5, None),  # 5
        (-12.9723, 1.618, 1.5345),
        (-216.148, d7, None),  # 7
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6525886B1/example-4")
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
out["lens_2_f"] = None  # this program cannot calculate it
out["lens_3_f"] = None  # this program cannot calculate it
print(json.dumps(out))
