"""Lithography lens for 248 nm, NA 0.75, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.2484  # um
STOP = 43
EPD = 1.0  # no value depends on it
DISTANCE = 44.99999  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    34: (0.0, 3.31422e-08, -2.83218e-12, -6.94259e-17, 6.89446e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1076.07977, 13.3935, 1.50839),  # 1
    (191.74628, 2.6787, None),
    (203.83543, 30.3586, 1.50839),
    (-281.63049, 0.1, None),
    (698.39441, 22.3225, 1.50839),  # 5
    (-386.51872, 12.858341, None),
    (474.23427, 25.26907, 1.50839),
    (-243.56953, 0.1, None),
    (555.3542, 13.3935, 1.50839),
    (158.39107, 12.669423, None),  # 10
    (-1459.40394, 13.3935, 1.50839),
    (239.04446, 20.31532, None),
    (-131.2247, 13.3935, 1.50839),
    (546.91788, 15.099178, None),
    (-176.15961, 13.3935, 1.50839),  # 15
    (-7754.62824, 18.664763, None),
    (-153.15107, 56.46173, 1.50839),
    (-214.76152, 0.08929, None),
    (-814.31313, 43.261435, 1.50839),
    (-183.40367, 0.08929, None),  # 20
    (1470.53178, 38.70826, 1.50839),
    (-358.57233, 0.08929, None),
    (643.08414, 28.890312, 1.50839),
    (-2416.29189, 0.08929, None),
    (237.16282, 41.777183, 1.50839),  # 25
    (4606.42948, 0.08929, None),
    (133.95397, 28.708461, 1.50839),
    (177.35032, 7.202218, None),
    (237.42959, 13.3935, 1.50839),
    (158.02115, 16.613035, None),  # 30
    (521.11453, 13.3935, 1.50839),
    (113.10059, 41.189093, None),
    (-157.49963, 13.3935, 1.50839),
    (269.77049, 23.416874, None),
    (-205.56228, 13.3935, 1.50839),  # 35
    (-244.89882, 5.826132, None),
    (-170.42662, 13.3935, 1.50839),
    (483.35645, 6.476227, None),
    (2151.04236, 23.455914, 1.50839),
    (-779.82637, 0.1, None),  # 40
    (-1578.31666, 31.115587, 1.50839),
    (-238.39783, 8.929, None),
    (INF, 7.8212, None),
    (25030.38813, 31.2515, 1.50839),
    (-317.9057, 0.1, None),  # 45
    (422.49997, 49.1095, 1.50839),
    (-818.65105, 59.359471, None),
    (3033.59836, 40.1805, 1.50839),
    (-813.42694, 0.08929, None),
    (239.06328, 44.645, 1.50839),  # 50
    (-11506.10547, 0.08929, None),
    (181.73186, 40.297673, 1.50839),
    (1121.02103, 8.827244, None),
    (-1156.72532, 17.858, 1.50839),
    (438.30163, 0.1, None),  # 55
    (128.66827, 63.530555, 1.50839),
    (328.26122, 2.6787, None),
    (305.11181, 48.192777, 1.50839),
    (739.10052, 11.137249, None),  # 59
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6538821B2/embodiment-2")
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
