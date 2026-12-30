"""Wide-angle lens with rear focus, 5 elements, 14.24 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.7  # no value depends on it

POSITIONS = {  # object distance, d5, d10
    1: (INF, 6.597, 20.595),
    2: (99.96, 4.698, 22.494),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.476e-05, -2.036e-07, 3.424e-10, 4.97e-13),
    2: (-0.25, -1.42e-05, -4.501e-08, -5.898e-09, 0.0),
    9: (0.0, -6.116e-05, 2.004e-07, 1.078e-09, -4.946e-12),
    10: (0.0, 6.755e-05, 6.377e-09, 2.166e-09, 5.787e-12),
}  # fmt: skip


def rows(d5, d10):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (56.461, 1.8, 1.6935),  # 1
        (10.312, 13.93, None),
        (28.238, 4.95, 1.883),
        (-100.246, 7.368, None),
        (INF, d5, None),  # 5
        (-14.73, 1.5, 1.71736),
        (32.457, 3.65, 1.72916),
        (-32.457, 0.1, None),
        (29.375, 5.3, 1.497),
        (-13.494, d10, None),  # 10
        (INF, 1.95, 1.5168),
        (INF, 1.4, None),
        (INF, 0.5, 1.5168),
        (INF, 0.1, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8169720B2/embodiment-1")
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
out["bf"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m"] = magnification(lens)
print(json.dumps(out))
