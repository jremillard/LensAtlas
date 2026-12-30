"""Camera lens, 7 elements, 90 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 9.314e-06, 3.03e-09, 1.904e-12),
    6: (0.0, 1.01e-05, 3.806e-09, 2.835e-12),
    12: (0.0, 1.946e-06, -4.265e-11, -1.258e-13),
    13: (0.0, 2.324e-06, 9.915e-11, -1.519e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (147.4, 9.0, 1.78472),  # 1
    (1117.99, 0.5, None),
    (222.16, 5.0, 1.71299),
    (45.38, 70.0, None),
    (106.67, 3.0, 1.49171),  # 5
    (106.67, 55.0, None),
    (-98.34, 5.0, 1.78472),
    (431.72, 10.0, 1.7725),
    (-133.0, 0.5, None),
    (299.99, 17.0, 1.71299),  # 10
    (-90.72, 0.5, None),
    (734.12, 5.0, 1.47171),
    (734.12, 183.287044, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5303087A/example-1")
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
