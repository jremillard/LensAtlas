"""Photographic lens, 16 elements, 8 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 16
EPD = 0.4  # no value depends on it

ROWS = [  # radius, thickness, index
    (75.464, 3.5, 1.7762),  # 1
    (37.173, 13.5, None),
    (653.666, 9.0, 1.48915),
    (-83.737, 0.2, None),
    (262.929, 2.4, 1.82548),  # 5
    (28.146, 1.04, None),
    (28.216, 13.5, 1.60718),
    (-104.871, 0.3, None),
    (41.68, 2.1, 1.88814),
    (21.541, 6.5, None),  # 10
    (43.716, 7.5, 1.81264),
    (-38.832, 2.1, 1.88814),
    (27.365, 43.17, None),
    (-66.789, 2.0, 1.72309),
    (28.47, 7.0, 1.7231),  # 15
    (-88.466, 13.2, None),
    (-85.462, 2.5, 1.81264),
    (74.53, 8.0, 1.5343),
    (-53.143, 3.7, None),
    (-129.855, 4.0, 1.48915),  # 20
    (-98.779, 0.2, None),
    (75.538, 6.5, 1.49845),
    (-83.118, 0.2, None),
    (71.723, 2.0, 1.85649),
    (41.188, 2.3, None),  # 25
    (53.646, 6.0, 1.49845),
    (-124.513, 0.2, None),
    (35.588, 7.0, 1.49845),
    (-2530.3, 2.0, None),
    (INF, 33.0, 1.58566),  # 30
    (INF, 13.2, 1.51872),
    (INF, 8.280349, None),  # 32
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5159493A/embodiment-3")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[28:-1])
print(json.dumps(out))
