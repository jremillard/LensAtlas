"""Camera lens, 7 elements, 39.241 mm, f/2.92. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d2, d9, d17
    1: (INF, 34.398, 5.15, 1.001579),
    2: (95.592, 19.327, 20.221, 1.005502),
    3: (70.572, 4.3, 35.248, 1.012678),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.45079e-05, 9.43548e-08, 3.1755e-10, -1.3482e-12),
    2: (0.0, -2.28821e-05, 1.00645e-07, 1.66808e-10, -8.57696e-13),
    8: (0.0, -5.59147e-05, 4.42255e-06, 6.14128e-08, -6.33674e-10),
    9: (0.0, 6.32831e-05, 4.92341e-06, 5.06627e-08, 3.73122e-11),
}  # fmt: skip


def rows(d2, d9, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-26.216, 2.0, 1.497),  # 1
        (-26.742, d2, None),
        (INF, 0.6, None),
        (12.679, 4.501, 1.72916),
        (-104.766, 1.019, None),  # 5
        (-57.168, 0.8, 1.68893),
        (16.626, 2.298, None),
        (-61.949, 1.306, 1.58313),
        (-32.364, d9, None),
        (-31.472, 1.95, 1.90366),  # 10
        (-17.916, 1.707, None),
        (-16.501, 0.8, 1.68893),
        (27.828, 2.739, None),
        (33.012, 3.502, 1.90366),
        (-84.494, 12.231, None),  # 15
        (INF, 4.0, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8797659B2/example-4")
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
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
