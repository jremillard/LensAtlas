"""Lithography lens with a mirror for 248 nm, 1:5, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20
EPD = 1.0  # no value depends on it
DISTANCE = 109.938  # of the object

ROWS = [  # radius, thickness, index
    (905.902, 21.468, 1.50855),  # 1
    (-481.69, 6.199, None),
    (279.015, 40.0, 1.50855),
    (440.354, 108.173, None),
    (-474.219, 24.325, 1.50855),  # 5
    (207.011, 26.515, None),
    (147.32, 15.819, 1.50855),
    (139.408, 26.093, None),
    (206.314, 35.344, 1.50855),
    (-448.575, 9.545, None),  # 10
    (663.422, 10.0, 1.50855),
    (178.897, 97.008, None),
    (1331.306, 14.81, 1.50855),
    (-1438.568, 0.1, None),
    (158.964, 16.767, 1.50855),  # 15
    (140.896, 117.293, None),
    (INF, 140.0, 1.50855),
    (INF, 20.0, 1.50855),
    (-727.538, 7.5, None),
    (-354.636, -7.5, "mirror"),  # 20
    (-727.538, -20.0, 1.50855),
    (INF, -85.0, 1.50855),
    (INF, 85.0, "mirror"),
    (INF, 1.028, None),
    (61.982, 9.584, 1.50855),  # 25
    (104.241, 0.231, None),
    (58.925, 4.902, 1.50855),
    (47.424, 5.638, None),
    (101.843, 7.511, 1.50855),
    (-755.266, 0.963, None),  # 30
    (-398.152, 19.613, 1.50855),
    (-477.463, 0.5, None),  # 32
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5638218A/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
print(json.dumps(out))
