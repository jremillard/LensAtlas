"""Projection system with a convex mirror in front, 17 lenses, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 25
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-0.7407804572, -0.003954111196549, 0.001104760798732, 5.906716535808e-05, -4.523853620089e-05, 1.44652404151e-06, 8.022042059205e-07, -5.935954723455e-08, -7.357336786216e-09, 8.361896347412e-10, 3.286947041775e-11, -6.245187793416e-12, -2.274507336361e-14, 2.634860406576e-14, -4.166540347063e-16, -5.935737320698e-17, 1.658515558774e-18, 5.559912798904e-20, -2.010560883813e-21),
    2: (64.9113587876, 0.0783413972073, -0.1418443989809, 0.07330836121137, -0.004358820945654, -0.01137233023413, 0.003825873880664, 0.0006134846136569, -0.000546308131349, 3.715767069055e-05, 3.526431239469e-05, -6.621812784103e-06, -1.02282325241e-06, 3.540332936903e-07, 3.320039086225e-09, -8.642929837558e-09, 4.639186187888e-10, 8.172315615454e-11, -7.295616964994e-12),
    3: (1.0931206561, 6.679871842875e-05, -0.04215209721566, 0.01696239038232, 0.005709095702911, -0.004715706855226, 0.0003472439694971, 0.0004037179044984, -7.593518591382e-05, -2.155092877919e-05, 6.237350171478e-06, 6.516139330919e-07, -2.782433373363e-07, -1.115767346556e-08, 7.415517240424e-09, 7.807451652548e-11, -1.07660720625e-10, -6.125316073998e-14, 6.644683083853e-13),
    12: (0.0, -0.005011176439366, -0.006213759850542, -0.001680762023462, 0.003895361432686, -0.00064197823765, -0.0008078785486065, 0.0002778624259855, 7.995960268603e-05, -4.38262602973e-05, -2.722459148703e-06, 3.523222026288e-06, -1.171710925451e-07, -1.555660168374e-07, 1.328962113959e-08, 3.590070265306e-09, -4.242378584183e-10, -3.387940724366e-11, 4.766172417557e-12),
    13: (0.0, 0.002990121990373, -0.01726187951844, -0.000712856227539, 0.003565089264206, -0.000175198788135, -0.0006822050195816, 6.702878185372e-05, 0.0001046015286267, -1.860172210602e-05, -8.696311911985e-06, 2.221078046474e-06, 3.475866834157e-07, -1.307643467434e-07, -3.655832904917e-09, 3.794385496976e-09, -1.481097791155e-10, -4.351524808198e-11, 3.442120342905e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.7173, -7.983, "mirror"),  # 1
    (-40.9716, -1.1382, 1.58313),
    (-9.3012, -5.8372, None),
    (4.2473, -2.5147, 1.89286),
    (7.4152, -0.1186, None),  # 5
    (-42.8143, -2.2778, 1.89286),
    (8.5893, -0.1189, None),
    (-18.8217, -3.0254, 1.6516),
    (5.8865, -0.5955, 1.84666),
    (-6.5705, -3.8415, 1.53775),  # 10
    (8.7206, -0.5438, None),
    (17.8497, -2.0647, 1.58313),
    (5.1432, -0.1473, None),
    (-8.7379, -3.5573, 1.804),
    (-24.3936, -7.6052, None),  # 15
    (11.7304, -0.595, 1.8),
    (-10.6061, -1.0493, None),
    (-20.7834, -2.8765, 1.80518),
    (9.1426, -7.1626, None),
    (-8.4063, -3.9094, 1.71299),  # 20
    (7.2536, -0.5958, 1.84666),
    (21.6581, -0.1186, None),
    (-5.5623, -1.7736, 1.80518),
    (-2.8802, -1.8497, None),
    (INF, -2.1981, None),  # 25
    (2.5954, -0.601, 1.59551),
    (-13.3039, -2.4164, 1.497),
    (4.7773, -0.1515, None),
    (37.4835, -2.356, 1.497),
    (6.1106, -0.1186, None),  # 30
    (-25.6485, -1.8049, 1.65844),
    (19.0039, -2.3854, None),
    (INF, -11.0166, 1.63854),
    (INF, -3.28, None),
    (INF, -0.655, 1.51633),  # 35
    (INF, -3.86261e-05, None),  # 36
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10466578B2/example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    index = -index  # an odd number of mirrors: the light runs backward
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
