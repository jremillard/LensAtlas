"""Lithography lens with two pierced mirrors and two images for 157 nm, 6 times smaller, NA 0.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1576  # um
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 41.365  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    9: (0.0, -1.688e-06, 1.5172e-10, -1.1366e-12, 1.305e-16, 1.7402e-18, -2.4094e-21),
    31: (0.0, -2.1332e-09, -1.157e-13, -2.4958e-18, 2.735e-23, -7.4436e-27, 1.5059e-31),
    36: (0.0, 1.7841e-09, 6.8616e-14, 3.6976e-18, 5.2619e-23, -2.331e-27, 2.8845e-31),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (207.804, 15.0, 1.55971),  # 1
    (7154.0, 85.706, None),
    (-148.152, 10.0, 1.55971),
    (-480.523, 27.979, None),
    (275.46, 21.0, 1.55971),  # 5
    (-420.424, 18.169, None),
    (91.68, 20.0, 1.55971),
    (231.534, 102.963, None),
    (-62.1, 5.0, 1.55971),
    (551.104, 10.065, None),  # 10
    (-77.91, 9.0, 1.55971),
    (-47.566, 1.0, None),
    (-281.444, 12.5, 1.55971),
    (-83.966, 1.0, None),
    (-1256.9, 17.0, 1.55971),  # 15
    (-69.116, 1.0, None),
    (99.668, 7.0, 1.55971),
    (60.79, 0.978, None),
    (63.022, 18.0, 1.55971),
    (-177.094, 1.0, None),  # 20
    (65.632, 5.0, 1.55971),
    (43.522, 9.388, None),
    (44.597, 7.0, 1.55971),
    (115.69, 20.474, None),
    (INF, -5.072, None),  # 25
    (INF, 16.14, None),
    (349.084, 11.5, 1.55971),
    (150.213, 131.449, None),
    (-163.77, 11.5, 1.55971),
    (-381.158, 17.158, None),  # 30
    (-228.356, -17.158, "mirror"),
    (-381.158, -11.5, 1.55971),
    (-163.77, -131.449, None),
    (150.213, -11.5, 1.55971),
    (349.084, -16.14, None),  # 35
    (220.905, 16.14, "mirror"),
    (349.084, 11.5, 1.55971),
    (150.213, 131.449, None),
    (-163.77, 11.5, 1.55971),
    (-381.158, 17.158, None),  # 40
    (INF, 44.1656, None),
    (-42.092, 21.059, 1.55971),
    (-51.728, 1.0, None),
    (-194.937, 18.0, 1.55971),
    (-113.392, 1.0, None),  # 45
    (-1132.0, 18.0, 1.55971),
    (-193.134, 1.0, None),
    (458.425, 18.0, 1.55971),
    (-386.456, 93.349, None),
    (171.069, 27.16, 1.55971),  # 50
    (-1302.6, 1.0, None),
    (115.683, 12.796, 1.55971),
    (79.902, 53.335, None),
    (-108.436, 37.18, 1.55971),
    (-140.231, 1.0, None),  # 55
    (171.662, 24.0, 1.55971),
    (-1877.0, 29.921, None),
    (-118.76, 37.456, 1.55971),
    (-131.389, 1.0, None),
    (153.982, 21.0, 1.55971),  # 60
    (1445.6, 1.049, None),
    (72.396, 20.001, 1.55971),
    (76.113, 1.0, None),
    (53.654, 49.996, 1.55971),
    (69.967, 16.341, None),  # 65
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6600608B1/table-1")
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
