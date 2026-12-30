"""Camera lens, 4 elements, 6.414 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    6: (-1.0, 0.001491962855, -0.007237656912, -0.0009941735345, 7.791150186e-06, 1.911545861e-05, -9.225005602e-07, 6.230067042e-05, -1.828585194e-05),
    7: (-1.0, 0.003663216868, -0.008818113701, -0.000867738673, -5.663043788e-05, -0.0003414160616, 0.0001507686815, 5.326874284e-05, -1.831932427e-05),
    8: (-4.1504, 0.006287614891, -0.002544350849, 0.002051490772, 8.469673589e-05, 0.0001507536334, -0.000875980669, 0.0004117396011, -5.37857725e-05),
    9: (-6.247, 0.01034331111, -0.01224801932, 0.004466616499, 0.0004606376438, -0.0006732784515, 0.0001196045157, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.9999, 2.783, 1.58913),  # 1
    (2.6452, 1.35, None),
    (INF, 0.608, None),
    (12.31, 5.032, 1.755),
    (-4.9054, 0.55, None),  # 5
    (12.9255, 1.262, 1.6336),
    (3.0611, 0.545, None),
    (5.9524, 2.65, 1.53391),
    (-6.6457, 5.7253, None),
    (INF, 0.5, 1.5168),  # 10
    (INF, 0.5, None),
    (INF, 2e-06, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9013811B2/example-1")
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
