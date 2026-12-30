"""Lithography lens with a mirror, 193 nm, NA 0.7, table 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1933  # um
STOP = 51
EPD = 1.0  # no value depends on it
DISTANCE = 35.0  # of the object

ROWS = [  # radius, thickness, index
    (407.048, 16.0, 1.560326),  # 1
    (-85814.0, 513.676, None),
    (524.134, 35.0, 1.560326),
    (-657.304, 8.785, None),
    (-587.479, 15.0, 1.560326),  # 5
    (1940.811, 25.643, None),
    (-324.153, 15.0, 1.560326),
    (-23676.0, 37.709, None),
    (-201.728, 15.0, 1.560326),
    (-422.094, 12.854, None),  # 10
    (-282.375, -12.854, "mirror"),
    (-422.094, -15.0, 1.560326),
    (-201.728, -37.709, None),
    (-23676.0, -15.0, 1.560326),
    (-324.153, -25.643, None),  # 15
    (1940.811, -15.0, 1.560326),
    (-587.479, -8.785, None),
    (-657.304, -35.0, 1.560326),
    (524.134, -422.676, None),
    (INF, 110.772, "mirror"),  # 20
    (373.692, 35.0, 1.560326),
    (-410.297, 50.772, None),
    (-222.817, 15.0, 1.560326),
    (317.101, 6.37, None),
    (349.335, 48.0, 1.560326),  # 25
    (-362.479, 1.0, None),
    (729.698, 34.0, 1.560326),
    (-931.019, 57.653, None),
    (371.363, 20.0, 1.560326),
    (210.389, 53.764, None),  # 30
    (-248.647, 17.0, 1.560326),
    (-428.501, 1.0, None),
    (937.198, 40.0, 1.560326),
    (-388.007, 113.824, None),
    (567.461, 30.0, 1.560326),  # 35
    (-4351.07, 1.0, None),
    (282.352, 22.0, 1.560326),
    (185.586, 56.362, None),
    (-234.431, 20.0, 1.560326),
    (-557.904, 132.665, None),  # 40
    (-408.165, 35.442, 1.560326),
    (-266.966, 1.0, None),
    (404.076, 17.0, 1.560326),
    (238.987, 14.763, None),
    (379.049, 43.0, 1.560326),  # 45
    (-737.556, 1.0, None),
    (245.637, 18.5, 1.560326),
    (178.878, 12.206, None),
    (245.508, 34.0, 1.560326),
    (2061.364, 10.0, None),  # 50
    (INF, 0.0, None),
    (168.071, 34.0, 1.560326),
    (473.781, 9.798, None),
    (1851.461, 22.0, 1.501436),
    (-494.253, 0.1, None),  # 55
    (-719.297, 12.0, 1.560326),
    (132.814, 0.1, None),
    (127.155, 34.78, 1.560326),
    (118.26, 11.187, None),
    (169.575, 35.0, 1.560326),  # 60
    (-844.545, 0.1, None),
    (111.623, 74.968, 1.501436),
    (1756.46, 0.1, None),
    (239.829, 26.117, 1.501436),
    (-500.0, 15.0, None),  # 65
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6496306B1/table-4")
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
out["magnification"] = magnification(lens)
print(json.dumps(out))
