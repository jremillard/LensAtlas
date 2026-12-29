"""US6801358B2/table-2: catadioptric microscope objective, 22 elements, 8.5701 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.193304  # um
STOP = 1
EPD = 11.998

ROWS = [  # radius, thickness, index
    (INF, -32.204, None),  # 1: stop
    (-101.014, 3.0, 1.560287),
    (25.381, 74.761, None),
    (-29.809, 5.0, 1.560287),
    (-31.309, 1.0, None),  # 5
    (183.355, 7.5, 1.560287),
    (-109.361, 0.5, None),
    (99.287, 7.0, 1.560287),
    (-250.439, 1.0, None),
    (50.01, 5.5, 1.560287),  # 10
    (118.693, 3.882, None),
    (-216.754, 4.0, 1.560287),
    (127.307, 44.956, None),
    (28.389, 24.0, 1.560287),
    (7.676, 0.683, None),  # 15
    (12.387, 3.0, 1.501235),
    (-10.095, 0.475, None),
    (-8.982, 5.497, 1.560287),
    (8.0, 0.093, None),
    (8.069, 3.0, 1.501235),  # 20
    (-9.002, 5.673, None),
    (INF, 0.0, "mirror"),
    (INF, -94.049, None),
    (60.16, -8.0, 1.560287),
    (158.201, -20.471, None),  # 25
    (34.636, -8.0, 1.560287),
    (65.45, 8.0, "mirror"),
    (34.636, 20.471, None),
    (158.201, 8.0, 1.560287),
    (60.16, 94.049, None),  # 30
    (INF, 0.0, "mirror"),
    (INF, -3.5, None),
    (INF, -2.5, None),
    (-26.228, -2.5, 1.501235),
    (12.608, -0.102, None),  # 35
    (12.417, -9.995, 1.560287),
    (-34.27, -2.11, None),
    (70.277, -2.0, 1.501235),
    (25.599, -36.553, None),
    (-139.138, -7.0, 1.560287),  # 40
    (75.025, -63.911, None),
    (-347.832, -6.0, 1.560287),
    (-60.817, -6.0, None),
    (-125.144, -9.0, 1.560287),
    (146.61, -0.5, None),  # 45
    (-69.321, -9.0, 1.560287),
    (482.42, -0.5, None),
    (-44.275, -10.217, 1.560287),
    (-474.223, -0.5, None),
    (-19.707, -10.437, 1.560287),  # 50
    (-30.002, -18.25, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US6801358B2/table-2")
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
