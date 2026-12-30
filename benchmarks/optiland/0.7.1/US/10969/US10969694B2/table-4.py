"""Lithography lens for three lines of the mercury lamp, 4:1, NA 0.5, second example. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.405  # um
STOP = 33
EPD = 1.0  # no value depends on it
DISTANCE = 32.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -7.786744e-08, 1.848792e-13, -3.67299e-17, 4.518481e-22, -5.082441e-26),
    12: (0.0, 2.126713e-08, -1.667932e-13, 5.50332e-17, -2.256047e-21, 1.553138e-25),
    13: (0.0, -3.208221e-10, 4.003467e-12, -1.493552e-16, 1.132035e-20, 3.321119e-25),
    16: (0.0, -1.528982e-07, 9.061448e-12, -4.642336e-16, -1.183157e-19, 5.546325e-23),
    20: (0.0, 4.209405e-08, -1.932385e-11, 3.430663e-16, 1.243714e-19, -8.442418e-24),
    27: (0.0, 3.188153e-09, -6.86369e-14, -7.754061e-18, -3.717181e-22, -9.780808e-27),
    45: (0.0, 3.306062e-08, 3.378666e-13, -8.714749e-18, -1.107411e-21, 8.329776e-27),
    52: (0.0, -7.214481e-08, 1.127048e-13, 3.609713e-17, -8.357575e-21, 2.966092e-25),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, 1.469595),  # 1
    (INF, 14.309414, None),
    (1601.454014, 26.901585, 1.569035),
    (-294.456255, 0.999673, None),
    (-365.921528, 10.0, 1.469595),  # 5
    (155.952102, 128.672266, None),
    (1006.522321, 54.587811, 1.469595),
    (-227.632906, 1.489165, None),
    (342.641138, 34.468472, 1.569035),
    (-2229.966423, 0.999519, None),  # 10
    (132.690286, 51.967707, 1.469595),
    (2320.259303, 17.147876, None),
    (3041.492254, 10.0, 1.469595),
    (77.021788, 49.779199, None),
    (-233.338737, 10.0, 1.469595),  # 15
    (149.949556, 15.488125, None),
    (-685.688179, 19.775505, 1.469595),
    (-133.540354, 13.726182, None),
    (-79.419439, 10.0, 1.469595),
    (165.215872, 60.547438, None),  # 20
    (-170.325752, 22.955284, 1.441484),
    (-124.247984, 11.269991, None),
    (-2190.071919, 45.538744, 1.441484),
    (-154.031663, 0.999098, None),
    (545.808992, 43.725244, 1.441484),  # 25
    (-229.40637, 0.999024, None),
    (-251.658109, 9.999296, 1.469595),
    (183.764519, 6.350105, None),
    (201.746931, 63.384469, 1.441484),
    (-193.321898, 1.96063, None),  # 30
    (-193.568772, 10.0, 1.569035),
    (-689.652145, 20.287795, None),
    (INF, -19.288279, None),
    (493.214873, 40.580058, 1.441484),
    (-242.367111, 0.998401, None),  # 35
    (-364.711933, 10.0, 1.530196),
    (194.064049, 3.392716, None),
    (195.755445, 61.886219, 1.441484),
    (-202.134241, 0.998153, None),
    (-258.368083, 10.0, 1.530196),  # 40
    (377.361849, 0.998542, None),
    (169.391266, 49.865594, 1.441484),
    (-819.400373, 17.47564, None),
    (-261.304523, 10.0, 1.469595),
    (306.761975, 0.998636, None),  # 45
    (201.764198, 39.01184, 1.441484),
    (-2408.075279, 0.999741, None),
    (211.234247, 41.343974, 1.441484),
    (-667.553865, 18.350777, None),
    (200.734892, 26.177613, 1.569035),  # 50
    (4959.675153, 6.684911, None),
    (-184342.133874, 10.0, 1.469595),
    (78.198234, 1.9946, None),
    (77.052486, 33.979903, 1.569035),
    (354.190244, 8.58586, None),  # 55
    (-3344.700847, 56.363175, 1.469595),
    (82675.596313, 2.005252, None),
    (INF, 5.0, 1.469595),
    (INF, 12.000001, None),  # 59
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10969694B2/table-4")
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
