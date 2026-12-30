"""Lithography lens with mirrors, 157 nm, NA 0.75, table 8. Optiland 0.7.1.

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
DISTANCE = 74.695  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 9.6251e-08, 4.0983e-12, -1.1849e-16, -6.65e-20, 4.802e-24),
    6: (0.0, -3.3841e-08, -1.4196e-12, -3e-17, 3.63e-21, -9.7759e-26),
    7: (0.0, -6.0739e-07, 1.1163e-11, -2.1261e-15, -2.42e-19, 6.4066e-25),
    10: (0.0, -8.5414e-07, 7.9335e-12, 1.243e-15, -5.82e-19, -2.3671e-23),
    12: (0.0, -4.7617e-07, -2.5968e-11, -4.851e-15, -5.94e-19, -7.0871e-23),
    14: (0.0, 1.952e-08, 4.6563e-11, 7.8448e-15, -1.83e-18, 2.1847e-22),
    16: (0.0, 1.1464e-07, -1.5979e-11, -9.7522e-15, 1.03e-18, -4.2695e-22),
    18: (0.0, -1.0844e-07, 7.1372e-12, 1.768e-14, -4.12e-18, 3.4001e-22),
    21: (0.0, 1.3727e-07, 2.1789e-12, 3.8522e-15, -3.43e-18, 5.1822e-22),
    24: (0.0, -6.8599e-08, -8.42e-13, -1.446e-16, 1.8e-20, 1.3348e-24),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-122.0212, 20.0, 1.559238),  # 1
    (-426.3504, 11.7819, None),
    (-170.7647, 31.8207, 1.559238),
    (-112.7426, 1.0, None),
    (677.6138, 30.9654, 1.559238),  # 5
    (-267.5441, 312.5891, None),
    (-457.1505, 25.0, 1.559238),
    (-136.1132, 1.0, None),
    (371.1954, 40.0, 1.559238),
    (90.1479, 33.3921, None),  # 10
    (INF, 14.7189, None),
    (81.7494, 31.6956, 1.559238),
    (-183.7422, 11.6085, None),
    (-78.5623, 20.0, 1.559238),
    (-139.7036, 16.2402, None),  # 15
    (164.6923, 27.8376, 1.559238),
    (-179.35, 4.804, None),
    (-126.8087, 20.0, 1.559238),
    (835.6533, 1.0142, None),
    (527.3214, 30.0, 1.559238),  # 20
    (471.2666, 68.6599, None),
    (-393.2785, 39.0529, 1.559238),
    (-162.7512, 5.1881, None),
    (-371.2256, 39.8874, 1.559238),
    (-127.4034, 1.0, None),  # 25
    (124.0028, 20.0, 1.559238),
    (6784.0168, 72.8779, None),
    (-236.1546, 20.0, 1.559238),
    (90.5253, 10.0, None),
    (425.4284, 280.1707, None),  # 30
    (-3000.0, -280.1707, "mirror"),
    (425.4284, 280.1707, "mirror"),
    (-3000.0, 13.0, None),  # 33
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6473243B1/embodiment-8")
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
