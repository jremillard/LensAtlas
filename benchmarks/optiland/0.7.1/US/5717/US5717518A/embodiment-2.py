"""Ultraviolet objective with mirrors for wafer inspection, NA 0.9, 0.2 to 0.4 µm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.245  # um
STOP = 1  # not given in the patent
EPD = 0.58  # no value depends on it

ROWS = [  # radius, thickness, index
    (-67.007, 4.0, 1.51027),  # 1
    (50.308, 2.0, None),
    (120.297, 6.0, 1.51027),
    (-37.494, 30.636, None),
    (24.138, 10.0, 1.51027),  # 5
    (13.441, 9.532, None),
    (-13.518, 7.546, 1.51027),
    (-17.997, 1.0, None),
    (34.465, 6.0, 1.51027),
    (-517.022, 1.0, None),  # 10
    (18.268, 10.0, 1.51027),
    (965.352, 4.181, None),
    (-30.177, 9.746, 1.51027),
    (-28.138, 7.892, None),
    (-19.346, 2.5, 1.51027),  # 15
    (-36.53, 1.0, None),
    (6.687, 5.026, 1.51027),
    (2.044, 0.017, None),
    (2.044, 2.0, 1.46918),
    (-90.635, 36.108, None),  # 20
    (-908.968, 7.0, 1.51027),
    (-1000.0, -7.0, "mirror"),
    (-908.968, -36.0, None),
    (48.244, -9.5, 1.51027),
    (63.204, 9.5, "mirror"),  # 25
    (48.244, 36.0, None),
    (-908.968, 7.0, 1.51027),
    (-1000.0, 1.5, None),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5717518A/embodiment-2")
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


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
