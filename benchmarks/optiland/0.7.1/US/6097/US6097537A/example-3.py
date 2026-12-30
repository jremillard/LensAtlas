"""Lithography lens with a concave mirror and an off-axis slit for 193 nm, NA 0.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.193  # um
STOP = 53
EPD = 1.0  # no value depends on it
DISTANCE = 125.1  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    43: (0.0, -5.64743e-09, 3.01731e-15, -4.87516e-19, -2.57273e-23),
    55: (0.0, 1.91005e-08, 1.83987e-13, 2.11392e-18, 2.9749e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -110.0, "mirror"),  # 1
    (-1788.71693, -33.0, 1.56033),
    (419.30758, -0.0972, None),
    (-250.51272, -40.0, 1.56033),
    (-2095.38285, -132.582944, None),  # 5
    (280.08897, -27.0, 1.56033),
    (286.06919, -0.1, None),
    (-2344.69801, -25.0, 1.56033),
    (-139.16277, -10.583805, None),
    (-230.81019, -45.0, 1.56033),  # 10
    (289.72574, -0.1, None),
    (396.50913, -17.0, 1.56033),
    (-202.10491, -2.545072, None),
    (-245.66623, -25.0, 1.56033),
    (-850.43638, -18.6, None),  # 15
    (191.90096, -17.0, 1.56033),
    (1441.97113, -8.542734, None),
    (-319.52135, -25.0, 1.56033),
    (-1032.91485, -35.03785, None),
    (229.55442, -18.0, 1.56033),  # 20
    (391.22655, -20.529633, None),
    (293.81625, 20.529633, "mirror"),
    (391.22655, 18.0, 1.56033),
    (229.55442, 35.03785, None),
    (-1032.91485, 25.0, 1.56033),  # 25
    (-319.52135, 8.542734, None),
    (1441.97113, 17.0, 1.56033),
    (191.90096, 18.6, None),
    (-850.43638, 25.0, 1.56033),
    (-245.66623, 2.545072, None),  # 30
    (-202.10491, 17.0, 1.56033),
    (396.50913, 0.1, None),
    (289.72574, 45.0, 1.56033),
    (-230.81019, 10.583805, None),
    (-139.16277, 25.0, 1.56033),  # 35
    (-2344.69801, 0.1, None),
    (286.06919, 27.0, 1.56033),
    (280.08897, 132.582944, None),
    (-2095.38285, 40.0, 1.56033),
    (-250.51272, 0.0972, None),  # 40
    (419.30758, 33.0, 1.56033),
    (-1788.71639, 347.180778, None),
    (1555.13047, 40.0, 1.56033),
    (-360.06064, 118.910547, None),
    (-397.98234, 21.0, 1.56033),  # 45
    (301.1671, 6.265312, None),
    (456.49362, 45.0, 1.56033),
    (-457.50529, 216.938305, None),
    (-912.13011, 24.0, 1.56033),
    (285.72541, 2.77946, None),  # 50
    (324.54787, 56.0, 1.56033),
    (-517.93077, 33.030511, None),
    (INF, 10.0, None),
    (232.91811, 25.0, 1.56033),
    (247.47594, 13.513156, None),  # 55
    (272.86464, 45.0, 1.56033),
    (-1299.32741, 13.009095, None),
    (181.50497, 55.0, 1.56033),
    (3103.88212, 57.514255, None),
    (122.5958, 33.0, 1.56033),  # 60
    (842.87047, 6.90683, None),
    (2024.08428, 12.0, 1.56033),
    (171.55062, 0.1, None),
    (121.1296, 45.0, 1.56033),
    (1872.51465, 6.0, None),  # 65
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6097537A/example-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
