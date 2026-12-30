"""Wide projection lens with a long space behind it, 11.8 mm, F/3, embodiment 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.59  # no value depends on it
DISTANCE = 858.55  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (32.79982, 3.5020967e-05, -8.659474e-08, 1.2542213e-10, -6.6214841e-14, -1.0583201e-17, 2.1834647e-20),
    2: (-3.143952, 3.8128909e-05, -1.3036009e-07, 2.3490044e-10, -1.595244e-13, -2.3343029e-18, 3.3386459e-20),
    22: (-96.65446, 1.8810461e-06, -1.372124e-07, -1.4116834e-10, 2.6262719e-12, -9.9308871e-15, 1.4447615e-17),
    23: (-2.165457, 3.4512883e-06, -3.2416442e-08, -4.9537585e-10, 3.3877491e-12, -9.6148395e-15, 1.1066089e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-523.6556, 4.0, 1.491),  # 1
    (514.0728, 0.2507191, None),
    (31.79713, 5.83051, 1.8155),
    (17.41408, 8.94829, None),
    (250.0999, 1.500401, 1.518206),  # 5
    (32.69828, 5.044313, None),
    (-50.54402, 17.00136, 1.808095),
    (-116.8878, 28.05658, None),
    (27.78104, 2.077707, 1.7847),
    (-379.0815, 1.499639, 1.82223),  # 10
    (192.1694, 1.933463, None),
    (INF, 13.95595, None),
    (-33.44034, 1.499981, 1.67003),
    (-17.82397, 0.4832298, None),
    (-15.78343, 1.498544, 1.80645),  # 15
    (15.78343, 5.389283, 1.784723),
    (188.8437, 0.2447158, None),
    (35.68195, 6.9571, 1.455999),
    (-31.56879, 3.626223, None),
    (33.3398, 5.424156, 1.51835),  # 20
    (-157.8581, 0.5667947, None),
    (83.18422, 3.34, 1.491),
    (-137.8496, 5.03, None),
    (INF, 26.0, 1.5168),
    (INF, 3.0, None),  # 25
    (INF, 2.74, 1.471693),
    (INF, 1.538908, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6452728B2/embodiment-5")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
