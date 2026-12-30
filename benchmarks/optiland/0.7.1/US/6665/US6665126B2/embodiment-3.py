"""Lithography lens with mirrors, 193 nm, NA 0.7, table 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1933  # um
STOP = 49
EPD = 1.0  # no value depends on it
DISTANCE = 35.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    10: (0.0, 1.02286e-10, 1.63583e-15, 2.22395e-20, -1.27469e-24, 1.30171e-28, -3.88631e-33),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (412.00283, 21.0, 1.560289),  # 1
    (13807.40229, 82.0, None),
    (INF, 473.169978, None),
    (INF, 0.0, None),
    (-253.51555, 16.0, 1.560289),  # 5
    (-544.16517, 27.805541, None),
    (-205.78974, 16.0, 1.560289),
    (-424.01744, 13.131367, None),
    (INF, 1e-05, "mirror"),
    (282.11038, 13.131367, "mirror"),  # 10
    (424.01744, 16.0, 1.560289),
    (205.78974, 27.805541, None),
    (544.16517, 16.0, 1.560289),
    (253.51555, 530.616842, None),
    (INF, 0.0, None),  # 15
    (INF, 63.77886, None),
    (636.23394, 27.336162, 1.560289),
    (-774.44237, 0.1, None),
    (638.45165, 27.867198, 1.560289),
    (-950.1095, 26.66851, None),  # 20
    (-332.85587, 38.386102, 1.560289),
    (866.08021, 18.442845, None),
    (-1525.57443, 47.039609, 1.560289),
    (-390.53318, 1.0, None),
    (1733.78965, 28.403565, 1.560289),  # 25
    (-524.35781, 0.1, None),
    (835.74339, 16.0, 1.560289),
    (298.64601, 57.5, None),
    (-259.59279, 16.0, 1.560289),
    (-411.70682, 1.0, None),  # 30
    (1128.90538, 36.253267, 1.560289),
    (-477.96774, 253.556594, None),
    (435.03169, 32.866003, 1.560289),
    (-2559.4243, 1.0, None),
    (275.15076, 16.0, 1.560289),  # 35
    (187.82645, 66.0, None),
    (-296.62496, 44.201058, 1.560289),
    (-690.6272, 135.986515, None),
    (4019.70777, 21.709054, 1.560289),
    (-800.9071, 1.0, None),  # 40
    (853.98857, 50.0, 1.560289),
    (254.20904, 12.39991, None),
    (408.20829, 38.016254, 1.560289),
    (-643.03332, 1.0, None),
    (228.71372, 16.0, 1.560289),  # 45
    (175.28033, 14.986197, None),
    (269.82502, 31.5, 1.560289),
    (20733.22818, -7.061102, None),
    (INF, 8.061102, None),
    (160.50399, 37.926522, 1.560289),  # 50
    (457.13661, 12.706908, None),
    (1597.64988, 23.273549, 1.560289),
    (-728.49646, 0.1, None),
    (-2709.38689, 37.761809, 1.560289),
    (120.00817, 10.277526, None),  # 55
    (171.38842, 38.22063, 1.560289),
    (-2029.55473, 0.1, None),
    (116.83775, 64.846281, 1.501436),
    (1815.17026, 0.1, None),
    (212.1591, 28.928425, 1.501436),  # 60
    (-501.97805, 15.000534, None),  # 61
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6665126B2/embodiment-3")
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
