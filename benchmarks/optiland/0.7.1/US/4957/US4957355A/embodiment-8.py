"""Camera lens, 12 elements, 20.399 mm, f/2.85. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d18, d21
    1: (INF, 3.5, 37.896),
    2: (203.926, 1.3, 40.095),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (0.0, -1.09e-05, 6.489e-09, -3.739e-10, 1.233e-12),
}  # fmt: skip


def rows(d18, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (28.812, 6.5, 1.49782),  # 1
        (90.75, 0.1, None),
        (26.141, 1.0, 1.79504),
        (11.2, 5.0, None),
        (24.099, 1.0, 1.67025),  # 5
        (9.688, 4.5, None),
        (-623.994, 1.0, 1.7481),
        (14.282, 8.0, 1.6727),
        (-41.455, 0.1, None),
        (38.129, 3.5, 1.69911),  # 10
        (262.071, 1.1, None),
        (-27.367, 3.4, 1.59507),
        (-16.025, 2.75, None),
        (-90.562, 3.75, 1.78797),
        (-28.133, 1.2, 1.7847),  # 15
        (65.224, 1.05, None),
        (-428.801, 3.2, 1.50137),
        (-20.385, d18, None),
        (-150.791, 5.0, 1.62041),
        (-13.658, 1.6, 1.73046),  # 20
        (-25.895, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4957355A/embodiment-8")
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
