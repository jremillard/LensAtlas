"""Projection system with a convex mirror in front, 18 lenses, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 29
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (0.0, 0.01369856278576, 0.01892970058353, -0.003061914761252, -0.0008697524570096, 0.000162033142582, 1.786575627385e-05, -4.110790516429e-06, -1.473527291231e-07, 5.449264570597e-08, -2.199044517814e-10, -3.636214087184e-10, 1.025506249095e-11, 9.645890703649e-13, -4.248048346102e-14, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 0.1642664019065, -0.03882307124025, -0.005895992938764, 0.003303111370316, -9.987011655234e-05, -0.000123954341241, 1.372646648945e-05, 2.136097479564e-06, -3.934839735236e-07, -1.123919575411e-08, 4.797089130134e-09, -1.02383672606e-10, -2.176076208716e-11, 1.044520702721e-12, 0.0, 0.0, 0.0, 0.0),
    3: (-0.922429105, 0.001066757756046, -0.002610971873815, 0.0002080860364351, 6.994764496907e-05, -1.056186448718e-05, -8.165112465005e-07, 2.266421818595e-07, -1.495767055442e-09, -2.497447247531e-09, 1.622674953013e-10, 1.194095538507e-11, -1.92640949332e-12, 1.130225765186e-14, 9.901031975832e-15, -3.239530745303e-16, -2.023059715859e-17, 8.68457087909e-19, 4.570723917466e-21),
    14: (0.0, -0.08352655979054, 0.04550302411117, -0.01126945645324, -0.002385737147772, 0.004006699192148, -0.0007705879669671, -0.0003937293016582, 0.0001480559315143, 1.238334645912e-05, -1.113622720935e-05, 4.775998147381e-07, 4.157413699868e-07, -4.886798955612e-08, -6.878462732767e-09, 1.401610301185e-09, 8.227735171742e-12, -1.414116980698e-11, 7.439602287928e-13),
    15: (0.0, -0.1128349008621, 0.007693647162399, 0.02644499608579, -0.003915600368834, -0.002920179780272, 0.0007127597747036, 0.000164064552041, -5.972962090658e-05, -3.965548275413e-06, 2.724295078371e-06, -3.15902887541e-08, -6.903621380142e-08, 4.03956710446e-09, 8.855032206056e-10, -8.44753789149e-11, -3.7140159735e-12, 5.947205129268e-13, -1.356238130318e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (52.9046, 0.7345, 1.53158),  # 1
    (58.4378, 8.6312, None),
    (8.3996, -9.7309, "mirror"),
    (2.5172, -2.0414, 1.80518),
    (3.9789, -0.0366, None),  # 5
    (22.3238, -0.8397, 1.89286),
    (6.1776, -0.0366, None),
    (-18.97, -1.4034, 1.62041),
    (6.16, -0.2478, 1.84666),
    (-7.9056, -1.6635, 1.53775),  # 10
    (11.3989, -9.9597, None),
    (-11.7388, -2.4062, 1.804),
    (150.7573, -0.4286, None),
    (-6.9219, -1.0104, 1.51007),
    (-8.9816, -0.2755, None),  # 15
    (-5.2799, -2.5641, 1.8061),
    (-9.5818, -1.7536, None),
    (194.6118, -1.481, 1.5168),
    (-3.0329, -2.0162, None),
    (4.7029, -0.3305, 1.6398),  # 20
    (-6.885, -2.662, None),
    (-37.8974, -3.1225, 1.8),
    (7.2652, -0.0366, None),
    (-11.8273, -2.7422, 1.755),
    (5.4796, -0.2572, 1.80518),  # 25
    (26.139, -2.547, None),
    (-3.9312, -1.8366, 1.80518),
    (-2.3649, -0.9283, None),
    (INF, -0.9182, None),
    (2.2004, -0.1838, 1.80518),  # 30
    (-33.5527, -1.9591, 1.59282),
    (3.5296, -0.0367, None),
    (-30.8115, -1.0097, 1.497),
    (5.2033, -3.1882, None),
    (-9.9948, -0.9663, 1.72916),  # 35
    (45.9818, -2.5495, None),
    (INF, -5.9328, 1.51633),
    (INF, 0.000985127, None),  # 38
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10451962B2/example-3")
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
