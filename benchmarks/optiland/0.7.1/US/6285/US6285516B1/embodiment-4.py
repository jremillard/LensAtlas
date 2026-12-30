"""Camera lens, 6 elements, 7.95 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.4  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.0031219, -0.003724259, 0.0002043428, -7.026712e-05, 4.129832e-06),
    2: (-0.5079924, -0.0001764746, 0.0006009977, -0.0001891236, 1.52388e-05),
    6: (-1.1099498, 0.002851851, 0.0008697337, -0.0001391654, 4.380509e-06),
    7: (-0.6719766, 0.003272193, 0.0002910208, 2.826309e-05, -6.524601e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-9.8988, 0.5, 1.64769),  # 1
    (4.0657, 0.43298, None),
    (6.5519, 1.86619, 1.83481),
    (-4.9689, 0.61101, None),
    (INF, 2.25385, None),  # 5
    (-6.3929, 1.3107, 1.8061),
    (-3.8413, 0.47143, None),
    (-4.3369, 0.5, 1.84666),
    (12.9974, 0.29051, None),
    (28.3278, 2.88018, 1.83481),  # 10
    (-5.4467, 4.86058, None),
    (INF, 1.78, 1.5168),
    (INF, -0.04371888, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6285516B1/embodiment-4")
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
