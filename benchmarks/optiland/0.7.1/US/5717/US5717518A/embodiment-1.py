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
    (1105.7, 4.0, 1.51027),  # 1
    (53.051, 2.5, None),
    (284.061, 5.0, 1.51027),
    (-57.181, 60.0, None),
    (39.782, 15.0, 1.51027),  # 5
    (13.379, 7.977, None),
    (-12.955, 5.169, 1.51027),
    (-17.192, 1.0, None),
    (42.964, 8.0, 1.51027),
    (-55.269, 1.0, None),  # 10
    (18.436, 8.0, 1.51027),
    (91.574, 6.253, None),
    (-20.802, 4.0, 1.51027),
    (-21.768, 17.12, None),
    (7.217, 5.494, 1.51027),  # 15
    (2.259, 3.0, 1.46918),
    (-11.76, 1.5, 1.51027),
    (373.721, 39.73, None),
    (INF, 7.0, 1.51027),
    (INF, -7.0, "mirror"),  # 20
    (INF, -36.0, None),
    (50.47, -9.5, 1.51027),
    (64.29, 9.5, "mirror"),
    (50.47, 36.0, None),
    (INF, 7.0, 1.51027),  # 25
    (INF, 1.5, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5717518A/embodiment-1")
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
