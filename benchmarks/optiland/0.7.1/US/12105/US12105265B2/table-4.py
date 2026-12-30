"""Camera lens, 7 elements, 2.715 mm, f/1.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.002476534, -3.47923e-05, 2.98606e-07, 1.12234e-09, 1.48213e-13),
    4: (0.0, 0.002630396, -2.71588e-05, 7.82635e-08, -1.37385e-08, 5.80338e-10),
    13: (0.18899425, -0.000812486, -2.48528e-05, -1.09049e-06, -6.10161e-09, -1.15192e-10),
    14: (1.3280726, -1.31042e-05, -4.92592e-05, -1.94446e-06, -1.001e-07, 5.68493e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (23.14014, 1.2, 1.651),  # 1
    (7.69289, 5.403, None),
    (-7.95251, 1.193, 1.5831),
    (-9.32706, 0.18, None),
    (-25.98132, 1.367, 1.618),  # 5
    (5.00627, 1.22, None),
    (46.46123, 4.237, 1.8081),
    (-11.65932, 1.595, None),
    (INF, 1.485, None),
    (7.92902, 1.563, 1.9591),  # 10
    (4.48, 5.37, 1.5952),
    (-6.70364, 0.278, None),
    (5.61157, 2.881, 1.5831),
    (7.20542, 1.702, None),
    (INF, 0.4, 1.5168),  # 15
    (INF, 0.885, None),
    (INF, 0.5, 1.5168),
    (INF, 0.55, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12105265B2/table-4")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
