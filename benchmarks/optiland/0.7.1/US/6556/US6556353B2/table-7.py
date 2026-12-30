"""Lithography lens for 157 nm, NA 0.82, table 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1576  # um
STOP = 35
EPD = 1.0  # no value depends on it
DISTANCE = 47.0085  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -2.72431e-07, 1.26326e-11, -9.13755e-16, 5.92353e-20, -2.71986e-24, 0.0),
    5: (0.0, -9.61981e-09, 1.64503e-13, 1.00819e-17, -5.48244e-22, 1.84903e-25, 0.0),
    15: (0.0, 9.81895e-09, -6.68314e-13, 3.85998e-17, -1.52515e-21, 3.7901e-26, -2.16775e-31),
    21: (0.0, 4.80843e-08, 2.39534e-12, 7.48626e-17, 6.52727e-21, -5.01082e-25, 0.0),
    24: (0.0, 6.33703e-08, -1.3583e-13, -6.4203e-17, 2.85755e-21, 1.02489e-25, 0.0),
    47: (0.0, 1.97953e-09, 2.11738e-12, -1.85924e-16, 7.15242e-21, -3.58848e-25, 0.0),
    49: (0.0, -5.72773e-08, 9.14803e-12, -3.52325e-16, -3.14111e-20, 5.97152e-24, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 13.0, 1.5593067),  # 1
    (163.9744790121, 22.2233, None),
    (-110.0, 31.524, 1.5593067),
    (1309.7024, 8.6729, None),
    (-533.3504005462, 49.9983, 1.5593067),  # 5
    (-192.9993, 1.0, None),
    (-24591.6249, 39.9873, 1.5593067),
    (-250.4844, 1.0136, None),
    (524.9113, 40.0, 1.4859),
    (-476.9535, 29.1413, None),  # 10
    (250.1273, 49.6664, 1.4859),
    (-995.9358, 1.0197, None),
    (160.0, 50.0, 1.4859),
    (INF, 5.7813, None),
    (-828.9399515899, 50.0, 1.5593067),  # 15
    (141.3803, 15.2837, None),
    (1443.62, 13.9389, 1.5593067),
    (93.7861, 73.1876, None),
    (-115.9482, 49.9517, 1.5593067),
    (-200.0113, 3.2043, None),  # 20
    (1540.1438494355, 13.4188, 1.5593067),
    (173.1392, 40.8651, None),
    (-139.0144, 13.0, 1.5593067),
    (-498.0228492883, 1.0018, None),
    (-1657.9961, 44.976, 1.4859),  # 25
    (-151.9461, 1.0, None),
    (18418.2668, 40.1874, 1.4859),
    (-250.0, 1.0, None),
    (731.9416, 48.4169, 1.4859),
    (-286.5709, 1.0, None),  # 30
    (-311.8261, 20.0, 1.5593067),
    (299.5589, 8.9374, None),
    (419.5013, 42.4661, 1.4859),
    (-617.4548, 5.0, None),
    (INF, 5.0392, None),  # 35
    (672.4545, 55.4673, 1.4859),
    (-265.9995, 1.0, None),
    (-361.4378, 20.2571, 1.5593067),
    (264.6026, 8.5924, None),
    (342.682, 53.6958, 1.4859),  # 40
    (-426.279, 1.0766, None),
    (252.2904, 42.0, 1.4859),
    (3572.9998, 1.0, None),
    (215.7677, 39.9999, 1.4859),
    (1650.3645, 1.0, None),  # 45
    (183.6896, 42.7255, 1.4859),
    (583.1447831868, 1.307, None),
    (576.4084, 49.8502, 1.5593067),
    (4068.1827427688, 1.0074, None),
    (382.0188, 49.9633, 1.5593067),  # 50
    (794.0176, 9.3388, None),  # 51
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6556353B2/table-7")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
