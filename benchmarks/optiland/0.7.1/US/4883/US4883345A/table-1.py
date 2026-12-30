"""Lithography lens 1:10, i-line 365 nm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.365  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 259.78958  # of the object

ROWS = [  # radius, thickness, index
    (143.869, 9.9757, 1.50415),  # 1
    (-81.463, 3.4292, 1.6025),
    (51.497, 14.0284, None),
    (540.127, 4.9879, 1.6025),
    (62.562, 41.7734, None),  # 5
    (-68.026, 9.664, 1.56226),
    (-74.295, 4.0526, None),
    (1355.174, 15.5871, 1.50415),
    (-73.556, 10.2875, None),
    (135.968, 10.5992, 1.53639),  # 10
    (-200.047, 13.0932, None),
    (81.78, 9.3523, 1.56226),
    (160.244, 24.0041, None),
    (-463.012, 9.664, 1.53639),
    (-146.454, 2.8057, 1.6025),  # 15
    (64.241, 34.9151, None),
    (49.495, 8.417, 1.62753),
    (30.04, 11.2227, None),
    (-16.997, 2.4939, 1.6025),
    (351.559, 11.5345, 1.50415),  # 20
    (-22.572, 1.247, None),
    (-654.159, 9.9757, 1.50415),
    (-74.328, 4.7515, None),
    (153.245, 11.5345, 1.53639),
    (-275.846, 8.7288, None),  # 25
    (50.468, 7.1701, 1.56226),
    (144.706, 10.911, None),
    (41.105, 7.274, 1.56226),
    (-387.53, 11.2227, None),
    (-95.337, 3.1174, 1.62753),  # 30
    (-291.362, 12.4697, None),  # 31
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4883345A/table-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
