"""Wide-angle lens, 12 elements, 20.442 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d18, d22
    1: (INF, 3.5, 37.886),
    2: (208.571, 1.328, 40.058),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (0.0, -1.043e-05, 3.801e-08, -6.003e-10, 1.742e-12),
}  # fmt: skip


def rows(d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (32.838, 5.5, 1.49782),  # 1
        (98.286, 0.1, None),
        (20.435, 1.0, 1.79504),
        (10.557, 4.5, None),
        (23.243, 1.0, 1.77279),  # 5
        (9.546, 3.8, None),
        (192.347, 1.0, 1.7481),
        (9.754, 8.0, 1.6727),
        (-54.36, 0.1, None),
        (40.298, 3.5, 1.69911),  # 10
        (224.269, 1.1, None),
        (-30.795, 3.5, 1.59507),
        (-16.084, 2.3, None),
        (-86.714, 3.75, 1.78797),
        (-18.905, 1.2, 1.7847),  # 15
        (63.203, 0.6, None),
        (-782.958, 2.5, 1.50137),
        (-18.19, d18, None),
        (-88.061, 4.0, 1.62041),
        (-16.625, 1.0, None),  # 20
        (-15.481, 1.6, 1.73046),
        (-22.97, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4957355A/embodiment-9")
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
