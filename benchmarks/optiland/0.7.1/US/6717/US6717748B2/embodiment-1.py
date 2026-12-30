"""Camera lens, 4 elements, 6.41 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-7.7682, -0.0018077, -0.0015109, 0.0, 0.0),
    9: (-5.5566, 0.0037295, -0.0018012, 9.7572e-05, 2.2157e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.3461, 3.5, 1.78472),  # 1
    (19.0636, 1.18, None),
    (10.3692, 0.79, 1.68893),
    (2.049, 2.36, None),
    (INF, 0.5, None),  # 5
    (4.8468, 4.3, 1.58913),
    (-4.166, 0.24, None),
    (5.982, 1.4, 1.50848),
    (5.0184, 4.15, None),
    (INF, 1.3, 1.5168),  # 10
    (INF, -0.006779, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6717748B2/embodiment-1")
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
