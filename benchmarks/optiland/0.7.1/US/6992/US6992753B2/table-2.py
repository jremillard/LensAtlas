"""Lithography lens of quartz glass and calcium fluoride for 193 nm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1933  # um
STOP = 31
EPD = 1.0  # no value depends on it
DISTANCE = 56.547  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -1.043917e-07, 1.99367e-12, -6.185713e-17, 1.5567064e-21, 0.0, 0.0),
    14: (0.0, 4.1696586e-09, 5.1370783e-14, -6.3648136e-19, 1.1298308e-23, 0.0, 0.0),
    20: (0.0, 1.6668944e-08, 4.1932499e-13, -1.8017385e-17, -1.3479851e-21, 0.0, 0.0),
    24: (0.0, 3.6207859e-08, -6.8092138e-13, -1.284953e-17, 9.1654745e-22, -1.2379453e-26, 0.0),
    41: (0.0, -1.7943845e-08, 1.5113875e-13, -1.5173149e-18, -5.3768657e-22, 1.9572269e-26, -5.6034618e-31),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (386.19988, 19.3836, 1.56033),  # 1
    (176.11882, 40.5368, None),
    (-120.27019, 14.84418, 1.56033),
    (-752.34031, 16.94739, None),
    (-193.68926, 43.95744, 1.56033),  # 5
    (-193.11849, 1.49881, None),
    (-800.41178, 40.72524, 1.56033),
    (-241.01622, 1.71589, None),
    (665.86187, 50.78774, 1.56033),
    (-543.47444, 2.80038, None),  # 10
    (299.94622, 49.58076, 1.56033),
    (INF, 1.02804, None),
    (280.05078, 35.5814, 1.56033),
    (1031.33951, 0.96637, None),
    (254.95106, 30.21404, 1.50146),  # 15
    (625.47047, 30.5666, None),
    (760.28968, 19.1469, 1.56033),
    (144.33889, 30.26912, None),
    (-387.19169, 14.93546, 1.56033),
    (171.27822, 88.21994, None),  # 20
    (-128.87969, 26.37371, 1.56033),
    (804.56997, 21.67043, None),
    (-568.56534, 51.55244, 1.56033),
    (956.2768, 10.22974, None),
    (INF, 35.85153, 1.50146),  # 25
    (-249.55109, 0.95857, None),
    (INF, 41.59329, 1.50146),
    (-262.54616, 13.12952, None),
    (289.97809, 56.2604, 1.56033),
    (1741.16072, 23.41975, None),  # 30
    (INF, 3.55767, None),
    (INF, 15.04007, 1.56033),
    (277.04146, 34.69651, None),
    (533.64771, 48.11803, 1.56033),
    (-472.16456, 15.66299, None),  # 35
    (INF, 33.04508, 1.56033),
    (-487.18119, 2.64145, None),
    (199.0587, 42.54712, 1.56033),
    (434.43189, 3.67554, None),
    (169.01722, 49.50387, 1.56033),  # 40
    (298.66572, 1.67775, None),
    (154.30305, 45.98675, 1.50146),
    (521.18603, 5.74402, None),
    (INF, 60.36445, 1.50146),
    (1664.80044, 11.12816, None),  # 45
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6992753B2/table-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
