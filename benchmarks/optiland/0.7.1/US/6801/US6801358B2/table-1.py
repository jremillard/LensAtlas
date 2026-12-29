"""US6801358B2/table-1: catadioptric microscope objective, 18 elements, 8.5293 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.193304  # um
STOP = 1
EPD = 0.42646

ROWS = [  # radius, thickness, index
    (INF, -32.038, None),  # 1: stop
    (81.983, 5.0, 1.560287),
    (18.305, 4.216, None),
    (-27.049, 5.0, 1.560287),
    (-61.738, 33.261, None),  # 5
    (1276.054, 7.0, 1.560287),
    (-83.831, 0.5, None),
    (79.482, 8.0, 1.560287),
    (-229.25, 1.0, None),
    (47.191, 7.0, 1.560287),  # 10
    (138.08, 66.471, None),
    (14.544, 4.0, 1.560287),
    (514.189, 7.697, None),
    (INF, 0.0, "mirror"),
    (INF, -77.947, None),  # 15
    (50.786, -8.0, 1.560287),
    (139.802, -22.299, None),
    (32.934, -8.0, 1.560287),
    (60.774, 8.0, "mirror"),
    (32.934, 22.299, None),  # 20
    (139.802, 8.0, 1.560287),
    (50.786, 77.947, None),
    (INF, 0.0, "mirror"),
    (INF, -3.5, None),
    (INF, -2.5, None),  # 25
    (-50.929, -5.724, 1.560287),
    (-41.159, -1.814, None),
    (302.166, -6.0, 1.560287),
    (24.557, -48.713, None),
    (544.674, -6.5, 1.560287),  # 30
    (89.379, -30.822, None),
    (-90.727, -12.569, 1.560287),
    (-64.505, -6.0, None),
    (-233.637, -8.0, 1.560287),
    (83.534, -0.5, None),  # 35
    (-92.578, -5.679, 1.560287),
    (1208.052, -0.5, None),
    (-50.386, -5.8316, 1.560287),
    (-146.956, -0.5, None),
    (-30.274, -5.971, 1.560287),  # 40
    (-56.351, -0.5, None),
    (-12.744, -7.155, 1.560287),
    (-12.195, -14.453, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US6801358B2/table-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        if index == "mirror":
            material = "mirror"
        else:
            material = IdealMaterial(index) if index else "air"
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=material,
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """From the last surface before the image plane."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {}
out["bf"] = abs(paraxial_focus(lens))
print(json.dumps(out))
