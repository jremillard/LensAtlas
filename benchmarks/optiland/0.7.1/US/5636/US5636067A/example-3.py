"""Camera lens, 5 elements, 38.04 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d10
    1: (INF, 4.5, 23.933007),
    2: (336.06, 4.781, 28.691),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.6268e-05, -1.5704e-07, 3.7071e-10, -4.9536e-12),
    9: (0.0, -1.7724e-05, 9.0155e-08, -1.5695e-09, -1.828e-11),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (15.1755, 5.832, 1.816),  # 1
        (69.1339, 0.4, None),
        (36.0631, 1.165, 1.69895),
        (9.5797, d4, None),
        (INF, 2.28, None),  # 5
        (38.4915, 4.539, 1.7725),
        (-10.2794, 0.978, 1.53256),
        (24.9835, 1.034, None),
        (102.4825, 1.587, 1.56907),
        (-160.6628, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5636067A/example-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
