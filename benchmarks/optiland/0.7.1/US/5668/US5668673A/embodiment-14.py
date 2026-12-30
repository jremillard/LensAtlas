"""Catadioptric lithography lens for 217 nm, 4 times smaller, NA 0.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.217  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 326.189  # of the object

ROWS = [  # radius, thickness, index
    (INF, 40.0, 1.53126),  # 1
    (-509.905, 0.5, None),
    (290.348, 57.79, 1.53126),
    (-302.026, 1.115, None),
    (-297.387, 15.0, 1.53126),  # 5
    (291.877, 584.373, None),
    (900.0, 30.0, 1.53126),
    (INF, 50.0, None),
    (-225.015, 20.0, 1.53126),
    (-550.38, 155.364, None),  # 10
    (-714.562, -155.364, "mirror"),
    (-550.38, -20.0, 1.53126),
    (-225.015, -50.0, None),
    (INF, -30.0, 1.53126),
    (900.0, -481.784, None),  # 15
    (-257.121, -35.0, 1.48295),
    (-306.348, -34.164, None),
    (-238.821, -15.0, 1.53126),
    (-202.203, -24.613, None),
    (-94514.655, -14.817, 1.53126),  # 20
    (1000.0, -965.156, None),
    (1192.217, 780.5, "mirror"),
    (239.014, 13.881, 1.48295),
    (701.943, 14.547, None),
    (-221.419, 40.0, 1.48295),  # 25
    (-252.472, 0.5, None),
    (138.449, 40.079, 1.48295),
    (-253.108, 0.5, None),
    (-249.34, 21.997, 1.53126),
    (313.176, 0.499, None),  # 30
    (335.839, 13.623, 1.48295),
    (22383.397, 0.5, None),
    (94.117, 45.0, 1.53126),
    (63.412, 4.289, None),
    (79.601, 40.0, 1.48295),  # 35
    (775.688, 26.439, None),  # 36
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5668673A/embodiment-14")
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
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
