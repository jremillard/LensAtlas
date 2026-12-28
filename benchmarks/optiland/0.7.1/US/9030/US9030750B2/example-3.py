"""US9030750B2/example-3: microscope objective, 13 elements, 2 mm, NA 1.3. Optiland 0.7.1.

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
    18: (0.0, 6.81197e-08, -3.08352e-10, 6.70196e-14, 6.32486e-14, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.0, 3.99, 1.786),  # 1
    (288.713, 0.98, None),
    (-151.126, 4.98, 1.72),
    (2.325, 2.84, None),
    (-3.106, 7.35, 1.72),  # 5
    (85.258, 4.66, 1.62),
    (-7.652, 3.49, None),
    (-253.129, 1.5, 1.618),
    (18.094, 6.04, 1.498),
    (-8.573, 0.97, 1.697),  # 10
    (-20.465, 0.99, None),
    (13.587, 6.72, 1.498),
    (-12.046, 1.03, 1.606),
    (11.489, 3.63, 1.498),
    (-194.205, 0.2, None),  # 15
    (INF, 1.5, 1.518),
    (INF, 0.2, 1.528),
    (INF, 0.0, 10001.0),
    (INF, 0.2, 1.557),
    (INF, 1.5, 1.518),  # 20
    (INF, 0.16, None),
    (11.836, 2.63, 1.603),
    (41.641, 0.24, None),
    (5.654, 3.48, 1.603),
    (9.109, 0.22, None),  # 25
    (2.663, 3.39, 1.518),
    (INF, 0.22, 1.515),
    (INF, 0.17, 1.522),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US9030750B2/example-3")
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
