"""Miniature camera lens, 7 elements, 5.99 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.189739, -0.03403957, 0.1339093, -0.2679514, 0.3331874, -0.2630081, 0.1322542, -0.04107038, 0.007187197, -0.0005451942),
    3: (-10.04923, -0.01445157, -0.05327979, 0.1790552, -0.263755, 0.2301107, -0.1253997, 0.04240644, -0.008223618, 0.000698618),
    4: (0.0, -0.01943312, -0.02849413, 0.1950621, -0.3651538, 0.3859427, -0.2486261, 0.09703402, -0.02103989, 0.001938348),
    5: (0.0, -0.009347567, 0.09128225, -0.1753665, 0.2619365, -0.2583123, 0.1620674, -0.05859297, 0.009911676, -0.0002350152),
    6: (0.0, 0.007131241, -0.2891398, 1.004019, -2.105216, 2.754117, -2.266826, 1.1397, -0.3195175, 0.03830912),
    7: (0.0, -0.05016306, 0.08871529, -0.288965, 0.5424434, -0.627003, 0.4520646, -0.1977791, 0.04807883, -0.004973947),
    8: (0.0, 0.01076671, -0.07765582, 0.107023, -0.09144181, 0.05049119, -0.01727036, 0.003501469, -0.0003848544, 1.745e-05),
    9: (0.0, 0.03781598, -0.1153633, 0.1334181, -0.09872242, 0.04777827, -0.0144681, 0.002618651, -0.0002587961, 1.074579e-05),
    10: (0.0, 0.06180126, -0.1239703, 0.1063273, -0.05777258, 0.02017964, -0.00443258, 0.0005867283, -4.248196e-05, 1.284399e-06),
    11: (0.0, 0.04191225, -0.08074851, 0.05505381, -0.02239962, 0.005878898, -0.0009888127, 0.0001020781, -5.861663e-06, 1.429945e-07),
    12: (0.0, 0.03944219, -0.04602305, 0.02158792, -0.00709231, 0.001624919, -0.0002489823, 2.38448e-05, -1.269815e-06, 2.843021e-08),
    13: (0.0, 0.03790054, -0.02833472, 0.01178912, -0.002966539, 0.0004617888, -4.482551e-05, 2.610423e-06, -8.171509e-08, 1.023464e-09),
    14: (0.0, -0.109489, 0.03113214, -0.001666118, -0.0007889285, 0.0001911197, -2.012228e-05, 1.153222e-06, -3.510512e-08, 4.461858e-10),
    15: (-10.73273, -0.05443553, 0.01641538, -0.002967208, 0.0003437877, -2.780548e-05, 1.621601e-06, -6.847407e-08, 1.937668e-09, -2.68316e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.746, None),  # 1
    (2.02, 0.8927, 1.544),
    (6.8631, 0.0606, None),
    (13.7704, 0.3, 1.671),
    (5.5147, 0.4194, None),  # 5
    (12.8088, 0.3037, 1.671),
    (10.9872, 0.2674, None),
    (43.8565, 0.371, 1.544),
    (-29.992, 0.3436, None),
    (INF, 0.4133, 1.614),  # 10
    (INF, 0.4815, None),
    (8.0376, 0.5157, 1.535),
    (-11.2188, 0.6195, None),
    (-18.2021, 0.6402, 1.535),
    (2.4793, 0.45, None),  # 15
    (INF, 0.21, 1.517),
    (INF, 0.4189, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11635587B2/example-1")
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
