"""Lithography lens for the i line (365 nm), NA 0.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.36501  # um
STOP = 37
EPD = 1.0  # no value depends on it
DISTANCE = 89.000239  # of the object

ROWS = [  # radius, thickness, index
    (674.00373, 32.749962, 1.612652),  # 1
    (255.79099, 15.824292, None),
    (753.4891, 29.0, 1.615481),
    (-521.28348, 0.5, None),
    (1634.67363, 25.707896, 1.615481),  # 5
    (-430.94046, 0.5, None),
    (590.55768, 30.0, 1.615481),
    (1245.94663, 0.5, None),
    (144.74344, 30.0, 1.615481),
    (136.6954, 16.290672, None),  # 10
    (330.77405, 34.1, 1.488581),
    (-298.94551, 3.957842, None),
    (1054.54724, 22.0, 1.615481),
    (97.21579, 25.780456, None),
    (-270.01224, 13.0, 1.612652),  # 15
    (177.77036, 28.145297, None),
    (-114.05314, 24.5, 1.612652),
    (-969.66322, 13.042605, None),
    (-270.14983, 27.5, 1.612652),
    (-162.64246, 2.808063, None),  # 20
    (1033.45954, 33.0, 1.615481),
    (-313.61572, 11.340905, None),
    (-717.03864, 33.0, 1.615481),
    (-278.74616, 0.5, None),
    (282.2663, 37.645466, 1.615481),  # 25
    (-1691.07048, 6.420389, None),
    (184.25661, 30.1, 1.612652),
    (381.79836, 23.815612, None),
    (449.16821, 25.0, 1.612652),
    (116.03462, 31.109623, None),  # 30
    (-199.58591, 14.0, 1.612652),
    (242.26929, 28.785121, None),
    (-118.70226, 18.0, 1.612652),
    (INF, 2.53234, None),
    (INF, 40.977494, 1.488581),  # 35
    (-152.71264, 19.258538, None),
    (INF, 18.950092, None),
    (INF, 29.218958, 1.615481),
    (-337.11944, 0.5, None),
    (587.85643, 34.2, 1.615481),  # 40
    (-770.21041, 0.5, None),
    (266.43515, 41.845851, 1.615481),
    (-911.74841, 5.455335, None),
    (-514.54003, 23.0, 1.612652),
    (202.47615, 1.366649, None),  # 45
    (195.96477, 42.917563, 1.615481),
    (-1525.42468, 0.5, None),
    (169.46376, 30.027503, 1.488581),
    (444.15624, 0.5, None),
    (117.25085, 33.2, 1.488581),  # 50
    (380.84073, 4.89067, None),
    (1129.12306, 22.5, 1.612652),
    (73.08551, 5.73197, None),
    (92.01491, 25.2, 1.488581),
    (883.78039, 0.5, None),  # 55
    (461.36832, 15.267985, 1.612652),
    (82.82409, 0.5, None),
    (64.47353, 23.334712, 1.612652),
    (INF, 19.499996, None),  # 59
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5856884A/embodiment-2")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
