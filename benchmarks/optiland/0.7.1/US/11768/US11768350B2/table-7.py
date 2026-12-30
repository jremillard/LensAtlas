"""Miniature camera lens, 4 elements, 9.71 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.49  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (-0.0902, 0.00198, -0.000807, 0.00219, -0.00324, 0.00222, -0.000745, 8.05e-05, 1.55e-05, -3.59e-06),
    5: (31.5, 0.0146, -0.00289, -0.00704, 0.0187, -0.0185, 0.0128, -0.00616, 0.00161, -0.000164),
    6: (-99.0, -0.0442, 0.0242, -0.0022, 0.000269, 0.000462, -0.000433, -0.000143, -2.53e-05, 3.86e-05),
    7: (0.187, -0.0836, 0.0582, -0.00918, 0.00594, -0.000398, 0.00282, -0.00657, 0.00279, 9.36e-14),
    8: (99.0, -0.00091, 0.00159, 0.0278, -0.0172, 0.00523, 0.0, 0.0, 0.0, 0.0),
    9: (2.02, 0.0217, -0.00488, -0.00505, 0.0238, -0.00948, -0.00856, 0.00659, 1.99e-15, 1.11e-15),
    10: (-63.0, -0.0198, -0.012, 0.00507, 0.00711, -0.00513, 0.00176, 0.000333, 0.0, 0.0),
    11: (1.22, -0.0385, -0.00255, 0.0152, -0.0213, 0.0158, -0.00442, 2.48e-12, -2.92e-15, 1.77e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 1.618, 1.6349),  # 1
    (INF, 1.618, 1.6349),
    (INF, 1.1326, None),
    (2.5066, 1.5952, 1.535),
    (-9.3886, 0.0527, None),  # 5
    (-133.027, 0.62, 1.615),
    (2.2079, 0.505, None),
    (-81.2138, 0.95, 1.6714),
    (-4.7524, 0.1167, None),
    (13.6238, 0.95, 1.615),  # 10
    (4.1499, 3.4015, None),
    (INF, 0.2427, 1.5441),
    (INF, 1.07, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11768350B2/table-7")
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
