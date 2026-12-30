"""Camera lens, 5 elements, 29.256 mm, f/3.5. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    6: (0.0, 0.00087758248, -0.00151652001, 0.000276817992, 8.24763455e-06, -3.8723576e-05, 7.03965729e-06, -1.04599428e-07, -7.0157659e-08),
    7: (0.0, 0.00022577739, -0.00016923628, -2.03990051e-06, -1.58872888e-07, 8.09765172e-07, -1.64028689e-07, -6.51270886e-08, 1.02350883e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (20.9219, 1.0, 1.92286),  # 1
    (13.1018, 1.5, None),
    (10.0, 2.6, 1.882997),
    (39.5181, 2.48, None),
    (INF, 4.0, None),  # 5
    (-8.9629, 3.0, 1.80348),
    (-6.8958, 2.2, None),
    (-9.0979, 0.85, 1.761821),
    (306.4999, 4.7, None),
    (49.0978, 5.2, 1.882997),  # 10
    (-41.2367, 2.48, None),
    (INF, 2.8, 1.55),
    (INF, 5.886465, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9170399B2/example-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
