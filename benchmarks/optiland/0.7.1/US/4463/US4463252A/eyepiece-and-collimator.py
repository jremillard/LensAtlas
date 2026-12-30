"""Night vision goggle eyepiece, 12 elements, 26.6 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (30.555809, 4.1, 1.59142),  # 1
    (-10.947386, 0.980942, 1.76167),
    (-26.213006, 0.39238, None),
    (19.12631, 5.5, 1.71616),
    (55.321973, 12.453708, None),  # 5
    (INF, 14.0, None),
    (-26.213006, 3.0, 1.60994),
    (-13.309553, 0.7, None),
    (26.213006, 0.981, 1.76167),
    (10.947386, 4.1, 1.59142),  # 10
    (-30.555809, 12.0, None),
    (36.321371, 4.6, 1.5783),
    (-35.508841, 1.9494, 1.9494),
    (399.999996, 0.475, None),
    (21.462911, 6.5, 1.60994),  # 15
    (40.817992, 1.71, 1.71),
    (122.38404, 11.6, None),
    (23.317088, 5.1, 1.62286),
    (-76.405867, 1.82, None),
    (-25.679215, 1.5, 1.5),  # 20
    (67.006164, 6.009971, None),
    (-14.388489, 0.0, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4463252A/eyepiece-and-collimator")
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
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
