"""Miniature camera lens, 6 elements, 4.22 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, -0.005811608, 0.02641164, -0.05609365, 0.0822553, -0.07438117, 0.0379666, -0.008758928),
    3: (32.03077, -0.03902261, 0.001206869, 0.05940339, -0.1079781, 0.08741578, -0.03798058, 0.00616508),
    4: (-4.554671, -0.2198479, 0.2221479, -0.2425703, 0.2674098, -0.2293582, 0.1061076, -0.01939547),
    5: (-2.769677, -0.1927045, 0.1888566, -0.1274024, 0.06190493, -0.02513533, 0.002903558, 0.001505806),
    6: (0.3518633, -0.05089726, 0.01269782, 0.004349564, -0.09468597, 0.1457334, -0.09463364, 0.02218201),
    7: (4.300062, -0.06489278, 0.1673093, -0.265715, 0.1983832, -0.06588769, 0.004547849, 0.001362724),
    8: (-1.189859, -0.03567133, 0.4025111, -0.6890226, 0.6127316, -0.292775, 0.07187921, -0.00718843),
    9: (-0.5455782, 0.0283215, 0.125039, -0.1923568, 0.1482845, -0.05702743, 0.01076097, -0.000803623),
    10: (-1.280944, 0.06567094, -0.140604, 0.08264989, -0.03233095, 0.008447423, -0.001408899, 0.0001100904),
    11: (0.3633943, 0.06401652, -0.1068832, 0.04673261, -0.01119327, 0.001099371, 3.671339e-05, -1.00326e-05),
    12: (-10.68293, -0.220934, 0.1317172, -0.06274697, 0.01860274, -0.003039324, 0.0002535446, -8.482499e-06),
    13: (-5.40534, -0.1382742, 0.07484503, -0.03063371, 0.007817975, -0.001139252, 8.625781e-05, -2.624275e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.331969, None),  # 1
    (2.1365558309, 0.581741, 1.544503),
    (8.8824019945, 0.286499, None),
    (4.5771666336, 0.24, 1.661172),
    (2.3885912257, 0.299626, None),  # 5
    (6.8385427586, 0.755493, 1.544503),
    (-4.1117979138, 0.355705, None),
    (-1.426862508, 0.39, 1.61422),
    (-1.57525909, 0.1, None),
    (2.5731066101, 0.44, 1.544503),  # 10
    (2.9792059816, 0.505134, None),
    (2.0611453536, 0.39, 1.534809),
    (1.1672627531, 0.3, None),
    (INF, 0.15, 1.563),
    (INF, 0.701174, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11835687B2/example-2")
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
