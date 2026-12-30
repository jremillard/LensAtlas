"""Camera lens, 5 elements, 100 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 2.9061e-07, 4.8643e-10, -5.8962e-13, 2.7363e-16, 4.2922e-19),
    9: (0.0, 6.3588e-07, -5.5569e-09, 2.6231e-11, -4.4906e-14, 3.2914e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (65.0, 6.0, 1.4914),  # 1
    (60.0, 1.5, None),
    (54.277, 10.8, 1.7725),
    (173.925, 4.86, None),
    (-122.142, 5.0, 1.75),  # 5
    (249.277, 15.01, None),
    (89.573, 9.01, 1.713),
    (-114.92, 35.17, None),
    (-28.806, 5.0, 1.4914),
    (-59.878, 27.95621, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4787721A/embodiment-23")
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
