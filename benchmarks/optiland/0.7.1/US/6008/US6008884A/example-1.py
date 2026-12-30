"""US6008884A, example 1: lens for printing chips with ultraviolet light, NA 0.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.2484  # um
STOP = 41
EPD = 1.0  # no value depends on it
DISTANCE = 60.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    34: (0.090293, -6.97976e-09, -5.81788e-13, -2.38374e-17, -6.34191e-22, 0.0, 0.0, 0.0),
    39: (4.380884, -1.97323e-09, 4.51378e-14, -1.51975e-18, 1.74755e-22, -7.41606e-27, 1.43029e-31, -3.90455e-37),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-552.07638, 18.0, 1.50839),  # 1
    (265.90878, 3.120094, None),
    (303.56674, 25.392455, 1.50839),
    (-350.79337, 0.5, None),
    (290.31959, 23.811936, 1.50839),  # 5
    (-624.97721, 0.5, None),
    (312.56146, 21.494338, 1.50839),
    (-797.18857, 0.5, None),
    (261.54552, 29.172376, 1.50839),
    (125.42248, 18.785151, None),  # 10
    (624.94963, 13.0, 1.50839),
    (168.74192, 19.57306, None),
    (-425.29079, 13.0, 1.50839),
    (305.76133, 20.876454, None),
    (-199.33811, 13.0, 1.50839),  # 15
    (856.4716, 28.817472, None),
    (-133.8855, 13.515883, 1.50839),
    (-1224.09463, 12.256929, None),
    (-424.87732, 25.795588, 1.50839),
    (-190.54844, 1.165877, None),  # 20
    (-1188.77588, 34.579068, 1.50839),
    (-245.12631, 0.5, None),
    (-17375.736, 39.303374, 1.50839),
    (-300.0, 0.5, None),
    (619.48904, 39.230416, 1.50839),  # 25
    (-600.0, 0.5, None),
    (333.78553, 38.548189, 1.50839),
    (-3403.39561, 0.834915, None),
    (200.0, 35.678083, 1.50839),
    (595.18114, 18.729269, None),  # 30
    (1345.40672, 15.064622, 1.50839),
    (150.40751, 33.035337, None),
    (-2376.89219, 13.177083, 1.50839),
    (153.73077, 46.252835, None),
    (-154.61578, 13.177083, 1.50839),  # 35
    (-693.63984, 27.484948, None),
    (-151.27474, 23.185494, 1.50839),
    (-41891.41764, 18.186222, None),
    (-780.08694, 25.875, 1.50839),
    (-216.11014, 2.191161, None),  # 40
    (INF, 12.65, None),
    (11593.32693, 39.563021, 1.50839),
    (-286.19552, 0.5, None),
    (449.04044, 49.37387, 1.50839),
    (-449.10638, 19.592109, None),  # 45
    (-285.87741, 21.961806, 1.50839),
    (-400.0, 4.52594, None),
    (404.59626, 28.919442, 1.50839),
    (2500.0, 3.401017, None),
    (278.77327, 34.590495, 1.50839),  # 50
    (1210.33063, 0.5, None),
    (161.0, 37.613837, 1.50839),
    (344.55156, 1.726253, None),
    (149.63156, 28.524224, 1.50839),
    (292.14056, 9.604067, None),  # 55
    (550.0, 13.0, 1.50839),
    (88.88938, 27.5, None),
    (85.56699, 65.287238, 1.50839),
    (492.74526, 12.80597, None),  # 59
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6008884A/example-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
