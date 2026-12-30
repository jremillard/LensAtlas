"""Camera lens, 12 elements, 100 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d21
    1: (INF, 15.87, 153.122414),
    2: (970.853618, 4.95, 164.049869),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, -7.869e-07, -5.331e-11, 1.765e-14),
}  # fmt: skip


def rows(d6, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (1039.279, 12.51, 1.72916),  # 1
        (7744.716, 0.41, None),
        (272.341, 7.13, 1.834),
        (92.782, 29.31, None),
        (731.794, 12.84, 1.7618),  # 5
        (-596.986, d6, None),
        (312.76, 5.3, 1.72916),
        (83.319, 37.82, None),
        (128.385, 36.69, 1.80518),
        (-459.874, 10.6, None),  # 10
        (-528.398, 6.52, 1.74),
        (64.793, 35.67, 1.8044),
        (-126.675, 11.8, None),
        (-114.137, 1.22, 1.5201),
        (-88.794, 7.34, 1.78472),  # 15
        (223.786, 10.72, None),
        (-288.491, 6.11, 1.80518),
        (-1508.807, 20.48, 1.7725),
        (-108.715, 0.41, None),
        (-299.707, 19.22, 1.618),  # 20
        (-95.521, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4934797A/example-4")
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
out["m_2"] = magnification(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
