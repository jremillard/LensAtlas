"""Zoom lens, 9 elements, 28.9 to 68 mm, f/3.5 to 8.2. Optiland 0.7.1.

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

POSITIONS = {  # d11, d17
    1: (9.05, 8.5),
    2: (3.5, 30.15),
    3: (1.49, 48.61),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 5.3606109e-05, 6.7837264e-08, 7.8976837e-09),
    11: (0.0, 3.1364516e-05, 4.0451026e-07, -5.3872249e-09),
}  # fmt: skip


def rows(d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-150.93, 1.2, 1.73077),  # 1
        (30.579, 2.81, None),
        (-17.266, 1.1, 1.83481),
        (-35.533, 0.2, None),
        (43.23, 6.9, 1.68893),  # 5
        (-34.06, 1.39, None),
        (20.054, 4.17, 1.48749),
        (-11.261, 1.2, 1.84666),
        (-18.1, 2.0, None),
        (-47.706, 1.35, 1.49176),  # 10
        (-24.144, d11, None),
        (-28.017, 2.63, 1.80518),
        (-15.358, 1.59, None),
        (-18.08, 1.35, 1.83481),
        (-40.859, 3.57, None),  # 15
        (-11.044, 1.4, 1.8061),
        (-37.661, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5164859A/example-5")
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
