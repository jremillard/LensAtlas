"""Camera lens, 4 elements, 1 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.2342, 6.0209, -6.399, 31.361, 374.18),
    4: (-1.5498, 2.6051, 5.361, -152.79, 435.03),
    8: (-3.914, 3.1002, -19.749, 22.207, 79.025),
    9: (-3.0074, 4.3944, -26.639, 26.483, 235.46),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.1724, 0.2145, 1.84666),  # 1
    (1.5727, 0.2566, None),
    (-0.4309, 0.2418, 1.50848),
    (-0.5138, 0.2756, None),
    (INF, 0.1627, None),  # 5
    (-1.9621, 0.6759, 1.62299),
    (-0.6005, 0.0286, None),
    (0.5114, 0.1716, 1.50848),
    (0.4588, 0.589, None),
    (INF, 0.186, 1.5168),  # 10
    (INF, -0.000783, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7002757B2/embodiment-2")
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
