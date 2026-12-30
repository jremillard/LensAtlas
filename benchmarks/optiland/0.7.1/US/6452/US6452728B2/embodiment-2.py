"""Wide projection lens with a long space behind it, 11.8 mm, F/3, embodiment 2. Optiland 0.7.1.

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
    (514.0728, 0.3460913, None),
    (32.46232, 5.741718, 1.8155),
    (17.70302, 7.509995, None),
    (61.35029, 1.513102, 1.5168),  # 5
    (28.64692, 5.370549, None),
    (-62.80119, 15.68162, 1.9525),
    (-591.8352, 29.28073, None),
    (27.42022, 2.96639, 1.84666),
    (523.2012, 1.640253, 1.835),  # 10
    (239.0524, 0.4799632, None),
    (INF, 10.7825, None),
    (-36.80036, 8.578273, 1.67003),
    (-21.68061, 0.8112146, None),
    (-17.80312, 1.499474, 1.80645),  # 15
    (17.80312, 5.136428, 1.80349),
    (166.289, 0.7903997, None),
    (36.07789, 7.570944, 1.455999),
    (-37.86468, 0.4496936, None),
    (37.05455, 5.229943, 1.5168),  # 20
    (-124.2783, 0.3900116, None),
    (83.18422, 3.34, 1.491),
    (-137.8496, 5.03, None),
    (INF, 26.0, 1.5168),
    (INF, 3.0, None),  # 25
    (INF, 2.74, 1.471693),
    (INF, 1.546789, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6452728B2/embodiment-2")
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
