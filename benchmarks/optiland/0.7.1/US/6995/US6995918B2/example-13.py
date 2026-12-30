"""Lithography lens with four mirrors on one axis for 157 nm, 5 times smaller, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.157  # um
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 385.595  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (2.151232, 2.07485e-08, 1.028497e-12, 1.000198e-16, -1.543777e-20, 3.311515e-24, -2.995664e-28),
    2: (1.565028, -1.030439e-08, -8.656324e-14, 1.01772e-17, -3.830427e-21, 5.161873e-25, -2.729459e-29),
    3: (-0.1579007, -1.873321e-10, -2.793967e-16, -3.56454e-21, 7.688159e-26, -1.127394e-30, 7.746168e-36),
    4: (-1.552277, -9.150769e-09, -8.581363e-14, -1.464695e-17, 2.978012e-21, -3.412103e-25, 1.755156e-29),
    7: (0.0, -1.11332e-08, 6.313114e-12, -4.925043e-16, 6.437342e-20, -4.171136e-24, 1.891343e-28),
    8: (0.0, 5.404994e-09, -2.805582e-12, 1.463407e-16, -4.789462e-20, 4.264568e-24, -3.356973e-28),
    10: (0.0, -1.606239e-07, 1.691804e-12, -2.762745e-15, 1.781576e-19, -4.525225e-23, -2.84683e-28),
    13: (0.0, 2.498212e-07, 1.350239e-11, 2.359108e-14, 5.612084e-19, -2.105753e-21, 1.040548e-24),
    14: (0.0, 4.979099e-07, -1.344689e-10, 4.588479e-14, -2.537504e-17, 7.650574e-21, -1.459197e-24),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-459.459, -335.573, "mirror"),  # 1
    (3067.293, 748.381, "mirror"),
    (-739.933, -391.713, "mirror"),
    (-573.829, 392.713, "mirror"),
    (INF, 60.0, None),  # 5
    (-130.197, 54.213, 1.56),
    (-119.178, 0.1, None),
    (117.405, 51.99, 1.56),
    (519.563, 6.291, None),
    (78.099, 41.649, 1.56),  # 10
    (1057.227, 0.1, None),
    (1050.175, 15.0, 1.56),
    (87.469, 11.904, None),
    (326.92, 29.31, 1.56),
    (-1292068.739, 30.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6995918B2/example-13")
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
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
