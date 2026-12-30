"""Camera lens, 11 elements, 18.435 mm, f/3.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.92  # no value depends on it

POSITIONS = {  # object distance, d16, d19
    1: (INF, 3.467, 37.958),
    2: (204.265, 1.92, 39.505),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, -4.541e-05, -1.53e-07, 2.059e-09, -1.569e-11),
}  # fmt: skip


def rows(d16, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (39.376, 1.6, 1.79668),  # 1
        (23.866, 4.3, None),
        (30.826, 7.2, 1.6516),
        (149.984, 0.1, None),
        (18.801, 1.0, 1.79668),  # 5
        (10.219, 4.7, None),
        (28.207, 1.0, 1.62041),
        (12.302, 2.5, None),
        (105.563, 1.2, 1.62041),
        (19.563, 11.8, 1.69911),  # 10
        (-22.773, 2.0, None),
        (-23.365, 4.5, 1.64831),
        (-17.244, 1.2, 1.86074),
        (90.144, 0.4, None),
        (96.165, 3.0, 1.66755),  # 15
        (-19.675, d16, None),
        (-58.405, 5.2, 1.59319),
        (-11.825, 1.4, 1.86074),
        (-14.529, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4957355A/embodiment-7")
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
out["bf_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
