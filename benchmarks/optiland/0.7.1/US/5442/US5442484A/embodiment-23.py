"""Projection television lens with gap for a mirror, 40 mm F/4.5, embodiment 23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.768377, 3.36042e-07, -1.6769e-10, -5.35577e-14, 3.18776e-17),
    6: (-0.387362, -7.71756e-07, 3.11739e-10, -1.08533e-12, 2.39659e-16),
    7: (-221.366534, -8.12804e-07, 5.72113e-09, -2.03842e-11, 2.49052e-14),
    8: (0.73206, 1.77862e-07, 1.19981e-09, 1.68784e-12, -2.51716e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (180.68905, 22.0, 1.6968),  # 1
    (206.04152, 0.2, None),
    (110.37469, 5.0, 1.61293),
    (53.37385, 16.72, None),
    (104.95392, 4.03, 1.5254),  # 5
    (36.18085, 107.92, None),
    (438.02979, 35.0, 1.49154),
    (-73.74918, 1.0, None),
    (INF, 88.88, None),
    (-259.71093, 5.28, 1.80518),  # 10
    (77.08544, 21.5, 1.72916),
    (-130.52172, 0.2, None),
    (966.10879, 7.5, 1.6968),
    (-290.87101, 0.2, None),
    (192.38328, 8.0, 1.6968),  # 15
    (8665.28884, 20.0, None),
    (INF, 71.0, 1.5168),
    (INF, 16.48306, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5442484A/embodiment-23")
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
