"""Lithography lens for 365 nm, NA 0.3, 1/2.5, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.365  # um
STOP = 35
EPD = 1.0  # no value depends on it
DISTANCE = 70.95  # of the object

ROWS = [  # radius, thickness, index
    (438.9848, 29.298, 1.61536),  # 1
    (-245.039, 8.217, None),
    (-166.0688, 19.157, 1.61298),
    (376.2596, 6.534, None),
    (785.8269, 24.879, 1.61536),  # 5
    (-272.5224, 0.833, None),
    (275.3049, 30.833, 1.61536),
    (-347.8966, 0.833, None),
    (257.325, 15.417, 1.61536),
    (123.5907, 21.196, None),  # 10
    (571.2622, 25.0, 1.48734),
    (-968.7476, 0.833, None),
    (154.2173, 14.583, 1.61536),
    (100.9802, 27.566, None),
    (-188.6211, 14.583, 1.61536),  # 15
    (265.1972, 61.127, None),
    (-116.3706, 15.417, 1.61298),
    (-265.4487, 7.179, None),
    (-179.9332, 24.447, 1.48734),
    (-149.1401, 0.833, None),  # 20
    (-369.4268, 17.894, 1.61536),
    (-192.0942, 0.833, None),
    (-904.4969, 19.479, 1.48734),
    (-242.2845, 0.833, None),
    (226.8559, 26.591, 1.61536),  # 25
    (-1048.27, 0.833, None),
    (216.9626, 21.096, 1.61536),
    (766.488, 0.833, None),
    (165.7666, 20.473, 1.61536),
    (383.2054, 5.876, None),  # 30
    (956.6166, 27.675, 1.61536),
    (87.2387, 18.2, None),
    (-201.4157, 12.5, 1.61298),
    (213.6915, 13.98, None),
    (INF, 22.494, None),  # 35
    (-138.4657, 12.5, 1.61298),
    (-2357.25, 8.609, None),
    (-241.524, 17.723, 1.61536),
    (-204.8462, 1.448, None),
    (-1852.25, 22.824, 1.61536),  # 40
    (-174.0053, 0.833, None),
    (268.5612, 28.273, 1.48734),
    (-355.5957, 0.833, None),
    (332.4732, 22.101, 1.61536),
    (-701.863, 9.127, None),  # 45
    (-273.724, 18.333, 1.61298),
    (155.0581, 3.328, None),
    (161.9132, 29.479, 1.61536),
    (-1617.27, 0.833, None),
    (188.0944, 29.979, 1.48734),  # 50
    (-532.8834, 87.293, None),
    (-1061.89, 17.9, 1.61536),
    (-186.0014, 4.601, None),
    (-126.4247, 12.5, 1.61536),
    (102.5376, 0.833, None),  # 55
    (73.4643, 17.917, 1.61536),
    (1587.7, 23.416, None),  # 57
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6084723A/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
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
print(json.dumps(out))
