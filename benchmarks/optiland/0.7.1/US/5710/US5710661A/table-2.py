"""Infrared panorama camera with a convex mirror, 3 to 5 µm, 360 degrees around, F/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.023  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.8709, 4.582883e-08, 5.760348e-12, 8.034235e-18, -3.226895e-20),
    3: (0.0, -2.691147e-06, 1.522851e-09, -1.137695e-12, 3.522315e-16),
    7: (0.0, -4.119103e-06, 4.199662e-09, -2.976186e-12, 8.726252e-16),
    11: (0.0, 2.038376e-05, -8.393839e-08, 3.964191e-10, -4.129972e-13),
    13: (0.0, -1.043506e-06, 9.458699e-09, 1.388398e-11, -2.469938e-13),
    15: (0.0, -6.187808e-06, -3.887525e-09, -1.918247e-10, 1.514982e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.381691, -198.037704, "mirror"),  # 1
    (-166.892478, -12.7, 2.4332),
    (63.664592, -11.227968, None),
    (97.636838, -2.54, 1.4097),
    (-32.991044, -100.282248, None),  # 5
    (-113.675414, -12.7, 2.4332),
    (75.781916, -18.208904, None),
    (25.50922, -2.54, 1.4097),
    (-27.8638, -2.734285, None),
    (114.555016, -2.54, 2.252),  # 10
    (-70.495668, -50.920142, None),
    (-34.160714, -5.08, 2.4332),
    (110.602014, -1.23444, None),
    (76.712572, -2.54, 2.252),
    (1206.67018, -5.977306, None),  # 15
    (INF, -25.4, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5710661A/table-2")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
