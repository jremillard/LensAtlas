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
    4: (-0.0701, 0.00241, -0.000718, 0.00215, -0.00324, 0.00222, -0.000745, 8.04e-05, 1.54e-05, -3.6e-06),
    5: (31.7, 0.0145, -0.00267, -0.00714, 0.0187, -0.0185, 0.0128, -0.00616, 0.00162, -0.000163),
    6: (-99.0, -0.0443, 0.0239, -0.002, 0.000362, 0.000464, -0.000446, -0.00015, -2.55e-05, 4.07e-05),
    7: (0.241, -0.0839, 0.0598, -0.0109, 0.00546, 0.00112, 0.00282, -0.00657, 0.00279, 9.36e-14),
    8: (15.8, -0.00791, 0.00971, 0.0276, -0.0194, 0.00666, 0.0, 0.0, 0.0, 0.0),
    9: (1.29, 0.0284, -0.00715, -0.00368, 0.0227, -0.00948, -0.00856, 0.00659, 1.81e-15, 1.09e-15),
    10: (28.0, -0.0269, -0.0159, 0.00199, 0.00855, -0.00513, 0.00176, 0.000333, 0.0, 0.0),
    11: (0.0909, -0.0416, 0.000908, 0.0132, -0.0208, 0.0158, -0.00442, 2.48e-12, -2.93e-15, 1.76e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 1.618, 1.6349),  # 1
    (INF, 1.618, 1.6349),
    (INF, 1.1326, None),
    (2.5079, 1.5845, 1.535),
    (-9.1988, 0.0461, None),  # 5
    (-118.74, 0.62, 1.615),
    (2.744, 0.5769, None),
    (-7.5014, 0.95, 1.6714),
    (-2.9061, 0.1276, None),
    (-9.9496, 0.95, 1.615),  # 10
    (6.1682, 3.3503, None),
    (INF, 0.2427, 1.5441),
    (INF, 1.05, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11768350B2/table-9")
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
