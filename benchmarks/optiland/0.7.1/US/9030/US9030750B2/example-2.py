"""US9030750B2/example-2: microscope objective, 13 elements, 2 mm, NA 1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 5.2

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    17: (0.0, 4.74734e-08, -2.5771e-10, 1.55521e-13, 4.49132e-14, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.232, 3.99, 1.786),  # 1
    (-60.987, 4.98, 1.713),
    (2.308, 2.86, None),
    (-3.041, 7.36, 1.729),
    (61.353, 4.68, 1.603),  # 5
    (-7.487, 3.5, None),
    (-231.449, 1.5, 1.624),
    (18.386, 6.05, 1.498),
    (-8.505, 0.98, 1.697),
    (-19.71, 1.0, None),  # 10
    (13.511, 6.72, 1.498),
    (-12.55, 1.03, 1.613),
    (11.434, 3.62, 1.498),
    (-95.573, 0.2, None),
    (INF, 1.5, 1.518),  # 15
    (INF, 0.2, 1.528),
    (INF, 0.0, 10001.0),
    (INF, 0.2, 1.557),
    (INF, 1.5, 1.518),
    (INF, 0.15, None),  # 20
    (11.264, 2.62, 1.498),
    (45.586, 0.22, None),
    (5.64, 3.46, 1.603),
    (9.283, 0.19, None),
    (2.63, 3.41, 1.518),  # 25
    (INF, 0.22, 1.515),
    (INF, 0.17, 1.522),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US9030750B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
            **extra,
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
print(json.dumps(out))
