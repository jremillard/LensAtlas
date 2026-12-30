"""Camera lens, 6 elements, 28.01 mm, f/3.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d12
    1: (INF, 2.923, 18.203557),
    2: (247.0, 3.085, 21.715),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -4.4885e-05, -9.6042e-07, 4.6523e-09, -9.4267e-11),
    10: (0.0, 8.0998e-05, -1.7389e-06, 5.6148e-08, -5.0784e-10),
}  # fmt: skip


def rows(d6, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (11.1543, 1.707, 1.816),  # 1
        (13.9417, 0.399, None),
        (16.6384, 1.969, 1.804),
        (50.1939, 0.398, None),
        (24.7971, 0.894, 1.6727),  # 5
        (7.539, d6, None),
        (INF, 0.999, None),
        (29.7771, 4.34, 1.7865),
        (-7.3084, 1.266, 1.53256),
        (22.6143, 0.703, None),  # 10
        (133.1529, 1.228, 1.56907),
        (-244.9912, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5636067A/example-4")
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
