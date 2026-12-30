"""Camera lens, 5 elements, 35.01 mm, f/2.88. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d4, d11
    1: (INF, 3.932, 20.721745),
    2: (310.05, 4.205, 25.108),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.2914e-05, -2.3788e-07, 5.1369e-11, -1.0904e-11),
    9: (0.0, 9.9727e-06, -1.3171e-07, 2.1854e-09, 6.2625e-13),
}  # fmt: skip


def rows(d4, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (13.718, 5.248, 1.804),  # 1
        (115.0867, 0.299, None),
        (61.734, 1.169, 1.68893),
        (9.1649, d4, None),
        (INF, 1.731, None),  # 5
        (33.5681, 5.005, 1.7725),
        (-13.1356, 0.297, None),
        (-14.4832, 0.9, 1.53256),
        (22.0822, 1.326, None),
        (63.0683, 1.651, 1.56907),  # 10
        (-212.3887, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5636067A/example-5")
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
