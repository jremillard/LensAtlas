"""Catadioptric lithography lens for 193.4 nm, 4 times smaller, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1934  # um
STOP = 39
EPD = 1.0  # no value depends on it
DISTANCE = 84.572625  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, -2.92039e-09, -4.12188e-14, 1.25546e-18, -5.5888e-23),
    20: (0.0, -2.92039e-09, -4.12188e-14, 1.25546e-18, -5.5888e-23),
    40: (-0.792468, -1.63748e-09, -3.74334e-14, -2.6143e-19, -5.75093e-23),
    43: (0.0, 5.39237e-09, -7.31731e-14, -1.82744e-18, 1.32937e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (871.16824, 27.0, 1.501265),  # 1
    (-380.20201, 1.0, None),
    (224.26749, 25.0, 1.501265),
    (258.64591, 15.740207, None),
    (1940.07786, 20.0, 1.501265),  # 5
    (387.03193, 17.466259, None),
    (-36301.92312, 22.948015, 1.501265),
    (517.35208, 349.972078, None),
    (352.71528, 45.0, 1.501265),
    (13713.82681, 271.046061, None),  # 10
    (410.96935, 40.0, 1.501265),
    (-1038.81277, 10.252945, None),
    (-428.47645, 20.0, 1.569285),
    (206.04444, 1.0, None),
    (210.5064, 40.0, 1.501265),  # 15
    (2181.36614, 35.003163, None),
    (-223.34109, 25.0, 1.501265),
    (-12905.5732, 20.67482, None),
    (-375.59609, -20.67482, "mirror"),
    (-12905.5732, -25.0, 1.501265),  # 20
    (-223.34109, -35.003163, None),
    (2181.36614, -40.0, 1.501265),
    (210.5064, -1.0, None),
    (206.04444, -20.0, 1.569285),
    (-428.47645, -10.252945, None),  # 25
    (-1038.81277, -40.0, 1.501265),
    (410.96935, -271.046061, None),
    (13713.82681, -45.0, 1.501265),
    (352.71528, -288.378273, None),
    (INF, 219.962086, "mirror"),  # 30
    (676.3505, 24.0, 1.501265),
    (-874.40286, 369.722215, None),
    (1254.34163, 28.0, 1.501265),
    (-976.8066, 14.522645, None),
    (-412.5945, 22.0, 1.501265),  # 35
    (-621.46447, 311.589802, None),
    (586.39212, 30.0, 1.501265),
    (3646.08543, 77.860846, None),
    (INF, 76.973258, None),
    (258.44076, 40.426938, 1.501265),  # 40
    (1223.19093, 0.2, None),
    (302.72739, 45.0, 1.501265),
    (5772.33218, 15.976633, None),
    (-1486.32264, 25.0, 1.501265),
    (-3965.41128, 15.769952, None),  # 45
    (252.90031, 55.697827, 1.501265),
    (951.03836, 19.992659, None),
    (152.4959, 47.403052, 1.501265),
    (88.34801, 8.850248, None),
    (106.89426, 66.198893, 1.501265),  # 50
    (-1279.55924, 1.0, None),
    (INF, 6.0, 1.501265),
    (INF, 16.0, None),  # 53
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6646797B2/example-1")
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
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
