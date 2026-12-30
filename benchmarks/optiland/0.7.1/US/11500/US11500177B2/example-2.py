"""Miniature camera lens, 5 elements, 7.48 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.37  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.4540844, -0.05599955, 0.247529, -0.5632209, 0.7966049, -0.7179478, 0.4132489, -0.1471218, 0.02952507, -0.002558869),
    3: (-4.18846, -0.09188089, 0.5412972, -1.306668, 1.892471, -1.755519, 1.048536, -0.3901997, 0.0823281, -0.007526543),
    4: (73.70623, -0.1250696, 0.8073263, -2.383797, 4.282126, -4.9384, 3.671259, -1.699862, 0.445826, -0.05060395),
    5: (-23.77146, -0.1854253, 4.051933, -24.83837, 90.48466, -207.5307, 302.5445, -271.605, 136.834, -29.57525),
    6: (-69.44394, 0.1559019, 0.07490225, -1.447909, 6.65172, -16.46466, 24.26647, -21.25443, 10.24333, -2.096625),
    7: (24.77963, 0.2943298, -0.941912, 4.59993, -14.33768, 28.09507, -34.66774, 26.06074, -10.8363, 1.901621),
    8: (-27.24213, -0.03776483, 0.1008855, -0.312953, 0.4882079, -0.4220682, 0.2101116, -0.06020403, 0.009278633, -0.0005984636),
    9: (-2.147926, 0.1139212, -0.1080951, -0.1966537, 0.4527111, -0.3812489, 0.1706519, -0.0432038, 0.005885486, -0.0003377039),
    10: (-2.592114, 0.1772529, -0.4160946, 0.4221001, -0.2314538, 0.07279666, -0.01202652, 0.0005327673, 0.0001178535, -1.330427e-05),
    11: (3.553361, 0.01863397, -0.1673438, 0.3231067, -0.317537, 0.1821514, -0.06302003, 0.01295951, -0.001461512, 6.978484e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.715, None),  # 1
    (1.7743, 1.1484, 1.544),
    (-11.3233, 0.1579, None),
    (13.8631, 0.5295, 1.671),
    (2.4768, 0.4607, None),  # 5
    (-6.6685, 0.3, 1.544),
    (7.2332, 1.9736, None),
    (-4.5564, 0.5529, 1.671),
    (-2.1084, 0.05, None),
    (-1.8841, 0.39, 1.544),  # 10
    (-4.5479, 0.2, None),
    (INF, 0.11, 1.517),
    (INF, 0.5263, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11500177B2/example-2")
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
