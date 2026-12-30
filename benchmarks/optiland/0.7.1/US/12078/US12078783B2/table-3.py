"""Wide-angle lens, 5 elements, 1.65 mm, f/2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.081  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26
    1: (-99.0, 0.40265, 0.45818, -9.3837, 66.383, -289.22, 841.52, -1675.8, 2290.9, -2113.2, 1256.2, -434.11, 66.176),
    2: (4.018, 0.89284, -2.7028, 67.058, -1154.8, 12451.0, -87844.0, 419660.0, -1368300.0, 2997400.0, -4210000.0, 3411800.0, -1206700.0),
    4: (79.7076, -0.71106, 69.837, -5646.8, 269080.0, -8256800.0, 170010000.0, -2396700000.0, 23182000000.0, -151230000000.0, 635710000000.0, -1554200000000.0, 1678800000000.0),
    5: (0.914, 0.66137, -35.571, 871.4, -13859.0, 147180.0, -1068600.0, 5350100.0, -18358000.0, 42080000.0, -60908000.0, 49452000.0, -16622000.0),
    6: (41.2107, -0.024968, -3.3902, 15.305, 391.13, -7999.2, 74163.0, -419390.0, 1545800.0, -3740800.0, 5745700.0, -5087900.0, 1979900.0),
    7: (6.8607, -0.061982, -0.46398, -3.9145, 79.19, -576.41, 2520.8, -7314.0, 14410.0, -19092.0, 16309.0, -8123.5, 1794.3),
    8: (-31.7011, 0.45997, -1.7834, -7.5293, 131.39, -818.35, 3059.2, -7531.0, 12539.0, -14030.0, 10125.0, -4261.3, 794.75),
    9: (-2.1572, 0.56953, -4.0211, 9.3775, 13.019, -154.48, 507.3, -971.5, 1206.8, -984.64, 509.21, -151.36, 19.704),
    10: (-0.9902, 0.12445, -3.9214, 14.934, -34.222, 52.95, -57.306, 43.896, -23.684, 8.7962, -2.1384, 0.30596, -0.019512),
    11: (-0.8873, -1.0079, 0.94451, -0.39785, -0.52754, 1.1069, -0.99422, 0.54447, -0.19468, 0.045636, -0.0067534, 0.00057089, -2.0936e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-500.0, 0.3929, 1.55),  # 1
    (2.9194, 0.3873, None),
    (INF, 0.0103, None),
    (4.4946, 0.635, 1.55),
    (-1.1145, 0.0872, None),  # 5
    (-5.5583, 0.23, 1.68),
    (4.0871, 0.1403, None),
    (-7.5665, 0.6904, 1.55),
    (-0.8464, 0.0313, None),
    (1.4423, 0.5199, 1.67),  # 10
    (0.7017, 0.641, None),
    (INF, 0.21, 1.52),
    (INF, 0.1584, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12078783B2/table-3")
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
