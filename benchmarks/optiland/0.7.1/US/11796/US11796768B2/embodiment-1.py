"""Wide-angle lens, 5 elements, 1.872 mm, f/2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.843243

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-197.85, 0.36274, -0.59038, 1.9759, -5.4146, 10.102, -12.087, 8.8626, -3.6102, 0.62039),
    3: (-67.795, 2.9791, -15.938, 72.221, -100.09, -413.26, 1624.4, -325.07, -4322.1, 3252.1),
    5: (-132.76, 0.58257, 7.0531, -182.78, 1742.8, -7281.7, 957.44, 105360.0, -357840.0, 383540.0),
    6: (-0.46014, -1.045, -0.22668, 18.991, -124.13, 448.33, -1040.0, 1582.8, -1452.3, 601.03),
    7: (-14.304, -0.82657, 0.44575, 0.38736, -6.3198, 21.341, -35.327, 20.406, 23.301, -31.107),
    8: (0.51026, -0.066413, -1.8169, 6.1322, -12.792, 19.135, -19.527, 12.636, -4.6301, 0.7171),
    9: (140.63, 0.33727, -1.3719, 3.0072, -3.9183, 3.5722, -2.3464, 0.92463, -0.094761, -0.040501),
    10: (-0.64905, 0.24039, -0.56956, 0.95475, -0.72389, 0.056851, 0.28526, -0.1751, 0.046632, -0.0072879),
    11: (-22.574, -0.11825, -0.90722, 1.7775, -1.7472, 0.96613, -0.36213, 0.10747, -0.013418, -0.001771),
    12: (-2.7504, -0.43558, 0.42701, -0.28828, 0.13307, -0.041861, 0.0085758, -0.0010393, 5.9305e-05, -5.2744e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.811, None),  # 1
    (6.782, 0.486, 1.5661),
    (1.376, 0.325, None),
    (INF, 0.007, None),  # 4: stop
    (2.53, 0.81, 1.5444),  # 5
    (-3.483, 0.077, None),
    (1.683, 0.23, 1.6153),
    (2.448, 0.065, None),
    (-14.707, 1.053, 1.5444),
    (-0.907, 0.03, None),  # 10
    (2.199, 0.539, 1.67),
    (0.786, 0.574, None),
    (INF, 0.21, 1.5168),
    (INF, 0.316, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11796768B2/embodiment-1")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=59.7)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
