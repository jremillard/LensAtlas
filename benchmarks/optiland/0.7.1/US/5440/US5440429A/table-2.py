"""Projection lens for a television tube, 65.9831 mm, F/1.0055. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-8.21038, 1.5942e-07, -4.17483e-09, 1.31097e-12, 6.48622e-17),
    2: (-2.816124, 2.37888e-07, -1.70578e-09, 1.83921e-13, 3.38065e-16),
    5: (1.08905, -2.20686e-06, 1.28304e-09, 8.05101e-13, -9.55977e-17),
    6: (-5.422146, 1.0331e-06, 1.0498e-09, 7.33517e-14, 1.21302e-15),
    9: (0.995996, -1.5484e-05, 3.69942e-08, -5.21292e-11, 3.0678e-14),
    10: (0.1, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (79.8528, 5.17, 1.492),  # 1
    (115.4313, 15.2235, None),
    (268.6895, 12.54, 1.517),
    (-84.1134, 0.2278, None),
    (53.6743, 4.4, 1.492),  # 5
    (53.182, 9.7429, None),
    (91.9917, 12.22, 1.517),
    (-116.1214, 27.872, None),
    (-43.7656, 3.3, 1.492),
    (-38.0, 10.0, 1.487),  # 10
    (INF, 13.1, 1.551),
    (-350.0, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5440429A/table-2")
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
