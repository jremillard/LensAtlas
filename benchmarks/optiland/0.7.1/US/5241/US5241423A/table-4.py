"""Catadioptric lithography lens for 193 nm, 4 times smaller, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 1.0  # no value depends on it
DISTANCE = 3.2  # of the object

ROWS = [  # radius, thickness, index
    (90.5124, 15.0029, 1.5607691),  # 1
    (142.8582, 1.5025, None),
    (182.2398, 25.9982, 1.5607691),
    (-299.07, 9.74, None),
    (-86.3963, 20.8177, 1.5607691),  # 5
    (-85.4725, 21.4984, None),
    (-241.1435, 9.5051, 1.5607691),
    (-279.9286, 11.347, None),
    (-65.7503, 9.515, 1.5607691),
    (-122.0252, 14.9563, None),  # 10
    (-467.2583, 15.0053, 1.5607691),
    (-421.69, 3.0012, None),
    (92.35, 15.0042, 1.5607691),
    (64.0283, 15.0038, None),
    (INF, 35.0, 1.5607691),  # 15
    (INF, 35.0, 1.5607691),
    (INF, 5.0056, None),
    (-199.4415, 10.0012, 1.5607691),
    (-161.8844, -10.0012, "mirror"),
    (-199.4415, -5.0056, None),  # 20
    (INF, -35.0, 1.5607691),
    (INF, -35.0, 1.5607691),
    (INF, -0.9026, None),
    (-57.6041, -9.5017, 1.5607691),
    (-920.0489, -0.4015, None),  # 25
    (-98.133, -11.2929, 1.5607691),
    (-316.5883, -2.0022, None),
    (-92.5216, -5.9018, 1.5607691),
    (502.4227, -0.5, None),
    (274.9772, -21.9375, 1.5607691),  # 30
    (-768.7248, -0.1933, None),  # 31
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5241423A/table-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
