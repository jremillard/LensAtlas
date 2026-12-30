"""Wide zoom projector lens 20.49 to 34.84 mm, F/2.07 to F/2.82, example 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2000.0  # of the object

POSITIONS = {  # d10, d20
    1: (17.3, 38.0),
    2: (9.04, 46.46),
    3: (2.37, 58.07),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-63284.3, 0.000114298, -3.93675e-07, 1.23347e-09, -1.82823e-12),
    4: (38.9146, 0.000108471, -4.47785e-07, 1.29272e-09, -2.60624e-12),
    11: (0.405991, -8.52607e-06, -1.63933e-08, 2.40787e-11, -1.38186e-13),
    12: (-3.65067, 8.01662e-06, -1.19792e-08, 0.0, 0.0),
    18: (-0.695081, 6.61517e-06, 2.89296e-08, -4.92831e-11, -1.7423e-13),
}  # fmt: skip


def rows(d10, d20):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (36.354, 1.5, 1.8042),  # 1
        (19.24, 4.7, None),
        (-1178.675, 2.52, 1.50914),
        (108.288, 8.51, None),
        (-70.418, 1.5, 1.48749),  # 5
        (56.812, 3.22, None),
        (36.686, 4.21, 1.80518),
        (962.797, 12.6, None),
        (-22.369, 1.2, 1.7725),
        (-45.658, d10, None),  # 10
        (27.081, 6.0, 1.6935),
        (-59.55, 0.67, None),
        (29.126, 3.69, 1.63854),
        (678.818, 1.03, 1.71736),
        (18.188, 5.44, None),  # 15
        (-25.443, 1.11, 1.62588),
        (-1311.448, 3.93, 1.5168),
        (-26.837, 1.52, None),
        (-102.054, 4.55, 1.58913),
        (-24.384, d20, None),  # 20
        (-73.529, 3.5, 1.834),
        (-37.06, 0.7, None),
        (INF, 3.0, 1.5168),
        (INF, 0.442, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6888682B2/example-4")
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
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["image_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["image_3"] = focus(lens)
print(json.dumps(out))
