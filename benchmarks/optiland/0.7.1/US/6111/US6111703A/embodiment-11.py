"""Camera lens, 5 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-2.589, -2.67104e-07, -1.20449e-09, 2.95698e-12, -1.09006e-14),
    10: (1.583, 3.16274e-06, 1.74665e-09, -6.97917e-13, 2.83112e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (38.715, 8.07, 1.72916),  # 1
    (77.173, 6.31, None),
    (-147.929, 3.13, 1.76182),
    (140.314, 4.04, None),
    (INF, 3.88, None),  # 5
    (86.204, 7.02, 1.62588),
    (32.623, 19.31, 1.7859),
    (-136.837, 13.8, None),
    (-25.648, 3.51, 1.52542),
    (-53.35, 45.329262, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6111703A/embodiment-11")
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
