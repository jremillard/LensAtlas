"""Miniature camera lens, 4 elements, 9.66 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.48  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    4: (0.0, 0.00115, -0.000143, 0.00136, -0.0016, 0.000908, -0.000246, 2.6e-05),
    5: (0.0, 0.018, -0.00331, 0.000852, 0.000683, -5.05e-06, -0.000303, 8.39e-05),
    6: (0.0, -0.0114, 0.0175, -0.00301, -0.000868, 0.000187, -3.58e-06, 1.61e-05),
    7: (0.0, -0.064, 0.0366, -0.00899, -0.00167, -0.00171, 0.00155, -0.000318),
    8: (0.0, 0.0264, -0.0266, 0.00711, -0.00365, 0.000289, 0.0, 0.0),
    9: (0.0, -0.0206, -0.00654, -0.00822, 0.00805, -0.002, 0.0, 0.0),
    10: (0.0, -0.125, -0.011, -0.00619, 0.0141, -0.00463, 0.0, 0.0),
    11: (0.0, -0.0687, -0.0326, 0.0318, -0.0113, 0.00141, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 1.544, 1.6349),  # 1
    (INF, 1.544, 1.6349),
    (INF, 1.1194, None),
    (2.4809, 1.241, 1.535),
    (-10.005, 0.2107, None),  # 5
    (-5.9163, 0.6414, 1.615),
    (2.6451, 0.3611, None),
    (32.2309, 0.772, 1.6714),
    (-17.3757, 0.0618, None),
    (2.1068, 0.5981, 1.615),  # 10
    (2.3614, 4.31, None),
    (INF, 0.21, 1.5441),
    (INF, 1.1618, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11768350B2/table-11")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
