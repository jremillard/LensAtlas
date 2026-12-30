"""Catadioptric lithography lens for 248 nm, 4 times smaller, NA 0.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 21  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 537.071  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, -9.80896e-11, -3.74676e-16, -8.30862e-22, -7.05084e-27),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-13337.695, 38.029, 1.508385),  # 1
    (-559.442, 0.1, None),
    (329.313, 71.406, 1.508385),
    (4423.247, 0.1, None),
    (208.809, 57.0, 1.508385),  # 5
    (247.488, 54.831, None),
    (889.869, 50.0, 1.508385),
    (140.636, 362.13, None),
    (-277.199, 15.0, 1.508385),
    (-485.421, 540.415, None),  # 10
    (-1017.359, -540.415, "mirror"),
    (-485.421, -15.0, 1.508385),
    (-277.199, -326.174, None),
    (-494.427, -48.25, 1.508385),
    (491.077, -38.033, None),  # 15
    (361.893, -10.0, 1.508385),
    (-260.009, -40.978, None),
    (-279.421, -17.86, 1.508385),
    (-543.231, -934.426, None),
    (1153.584, 773.262, "mirror"),  # 20
    (187.601, 29.381, 1.467877),
    (-1450.353, 6.033, None),
    (-391.392, 9.0, 1.508385),
    (179.475, 3.183, None),
    (213.669, 29.199, 1.467877),  # 25
    (-621.952, 0.1, None),
    (137.369, 29.803, 1.508385),
    (458.595, 0.1, None),
    (135.18, 28.421, 1.467877),
    (268.007, 0.1, None),  # 30
    (121.989, 16.84, 1.508385),
    (87.217, 11.99, None),
    (111.525, 42.765, 1.467877),
    (841.067, 19.747, None),  # 34
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5668673A/embodiment-9")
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
