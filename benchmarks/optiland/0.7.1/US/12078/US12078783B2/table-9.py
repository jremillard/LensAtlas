"""Wide-angle lens, 5 elements, 1.64 mm, f/2.55. Optiland 0.7.1.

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
    1: (-86.9177, 0.3198, 0.363, -5.2938, 27.096, -86.85, 189.77, -288.95, 306.41, -221.71, 104.28, -28.713, 3.5063),
    2: (51.5323, 0.59919, -0.31282, -8.988, 109.24, -726.05, 3167.8, -9392.0, 18964.0, -25576.0, 21958.0, -10818.0, 2323.4),
    4: (-99.0, -0.25266, -3.37, -0.45331, 12517.0, -818670.0, 26902000.0, -539400000.0, 6986000000.0, -58850000000.0, 311950000000.0, -946050000000.0, 1252600000000.0),
    5: (4.4594, -0.84752, 0.53311, -15.671, 447.78, -8179.4, 93705.0, -683370.0, 3232900.0, -9920400.0, 19094000.0, -20977000.0, 10046000.0),
    6: (-99.0, -0.2518, 2.9199, -87.314, 928.67, -6137.2, 28375.0, -93473.0, 216320.0, -340900.0, 346160.0, -203140.0, 52145.0),
    7: (-6.3887, -0.14702, 4.8174, -59.294, 359.05, -1394.4, 3814.7, -7572.3, 10861.0, -10946.0, 7330.2, -2919.9, 522.54),
    8: (-99.0, 0.11757, 2.2257, -17.325, 66.655, -191.12, 479.01, -995.6, 1527.2, -1595.0, 1060.8, -403.86, 66.913),
    9: (-2.1896, 0.46059, -3.4014, 11.27, -22.124, 31.93, -58.697, 132.03, -213.48, 212.41, -125.21, 40.326, -5.4814),
    10: (-0.7531, 0.16834, -3.4872, 13.162, -31.13, 49.262, -53.175, 39.685, -20.525, 7.2432, -1.6692, 0.22702, -0.013851),
    11: (-0.8945, -1.1407, 1.4985, -1.8095, 1.6001, -0.96439, 0.37314, -0.07746, -0.0013153, 0.0057886, -0.0016484, 0.00021481, -1.1326e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-11.6512, 0.3822, 1.55),  # 1
    (11.5769, 0.4525, None),
    (INF, 0.0357, None),
    (-500.0, 0.5863, 1.55),
    (-2.2164, 0.0914, None),  # 5
    (2.7436, 0.23, 1.68),
    (2.6724, 0.1137, None),
    (-8.3942, 0.7925, 1.55),
    (-0.7019, 0.0321, None),
    (1.6624, 0.4369, 1.67),  # 10
    (0.6576, 0.6638, None),
    (INF, 0.21, 1.52),
    (INF, 0.1736, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12078783B2/table-9")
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
