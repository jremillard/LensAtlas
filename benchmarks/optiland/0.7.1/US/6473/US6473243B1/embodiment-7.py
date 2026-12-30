"""Lithography lens with mirrors, 157 nm, NA 0.75, table 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1576  # um
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 97.4647  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 7.4338e-08, 1.4821e-12, 2.834e-16, 1.0465e-21, 2.3982e-24),
    6: (0.0, -3.1895e-08, 1.5252e-12, -1.5642e-16, 1.0493e-20, -7.279e-25),
    7: (0.0, -1.8862e-07, -2.5593e-12, -1.2889e-15, 1.3308e-19, 2.2662e-23),
    12: (0.0, -1.7279e-07, -2.6931e-11, -2.7058e-15, -2.7673e-19, -8.2067e-23),
    16: (0.0, -7.8055e-08, 2.4611e-11, -3.3373e-15, -5.8685e-19, 6.5684e-23),
    18: (0.0, 1.4844e-08, -1.7927e-11, 3.0001e-15, 3.4128e-19, -7.3746e-23),
    21: (0.0, 9.0882e-08, -1.6366e-12, 1.4369e-16, -9.1173e-20, 4.3321e-24),
    24: (0.0, 1.3982e-08, 2.9315e-13, 8.0049e-17, -2.5823e-20, 1.2241e-24),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-133.8316, 35.0, 1.559238),  # 1
    (-116.4714, 1.0, None),
    (-554.1774, 20.5256, 1.559238),
    (-213.725, 25.1023, None),
    (-261.9616, 20.0289, 1.559238),  # 5
    (-168.6391, 200.3246, None),
    (-96.4098, 25.0, 1.559238),
    (-163.9518, 5.8731, None),
    (782.1145, 40.0, 1.559238),
    (-194.0414, 1.1373, None),  # 10
    (INF, 20.6498, None),
    (104.9826, 24.2585, 1.559238),
    (-1294.5816, 10.7993, None),
    (-152.5389, 20.0, 1.559238),
    (-858.7147, 38.4039, None),  # 15
    (798.252, 20.1464, 1.559238),
    (198.7615, 4.1296, None),
    (261.7539, 29.0815, 1.559238),
    (-501.0834, 63.3677, None),
    (3299.4456, 30.0, 1.559238),  # 20
    (360.6533, 39.6971, None),
    (1401.8392, 34.4568, 1.559238),
    (-170.8148, 5.9831, None),
    (266.5085, 24.4029, 1.559238),
    (-370.3218, 38.2791, None),  # 25
    (255.6101, 39.9997, 1.559238),
    (-1343.1549, 49.5384, None),
    (-142.9084, 21.2041, 1.559238),
    (112.3957, 14.2675, None),
    (427.9297, 284.4437, None),  # 30
    (-3734.1426, -284.4437, "mirror"),
    (427.9297, 284.4437, "mirror"),
    (-3734.1426, 13.3911, None),  # 33
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6473243B1/embodiment-7")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
