"""Endoscope objective, 13 elements, 1 mm, f/7.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.2757, 0.0018319, -2.9742e-05, 5.8713e-07, 4.1324e-08, -8.6217e-09, 5.2716e-09, 3.1216e-12, -1.6519e-10, -1.153e-13),
    16: (-0.7357, -0.0011837, 0.016746, -0.012472, -0.010773, -0.011794, 3.8049e-10, 3.2762e-17, -9.0619e-19, -3.7055e-22),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.1744, 0.3522, 1.78472),  # 1
    (2.1612, 0.7383, None),
    (-27.5173, 0.2483, 1.67003),
    (1.7754, 0.4832, None),
    (-12.2444, 0.2248, 1.6935),  # 5
    (4.1759, 0.9089, None),
    (45.2934, 0.2081, 1.883),
    (3.1181, 0.9904, 1.64769),
    (-2.1117, 2.4683, None),
    (-3.8865, 0.89, 1.883),  # 10
    (0.9464, 0.3222, 1.64769),
    (-2.1675, 0.2685, None),
    (INF, 0.3895, None),
    (-1.178, 0.2752, 1.7859),
    (-0.6712, 1.2807, 1.56384),  # 15
    (-1.917, 0.1342, None),
    (INF, 0.6712, 1.51633),
    (INF, 0.8725, None),
    (10.2985, 0.9396, 1.53256),
    (-2.4095, 0.3356, 1.84666),  # 20
    (-4.0391, 0.0671, None),
    (4.7344, 1.0739, 1.72916),
    (-4.7344, 0.3356, 1.72825),
    (3.2639, 1.2081, None),
    (INF, 2.3491, 1.54869),  # 25
    (INF, 5.1801, 1.695),
    (INF, 0.0013, None),
    (INF, 0.7262, 1.695),
    (INF, 0.0011, None),
    (INF, 0.3356, 1.5166),  # 30
    (INF, -0.1584779, None),  # 31
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4986642A/embodiment-21")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
