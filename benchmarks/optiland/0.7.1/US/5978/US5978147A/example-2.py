"""US5978147A/example-2: microscope objective, 13 elements, 2 mm, NA 1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 5.2

ROWS = [  # radius, thickness, index
    (13.691, 1.6, 1.57501),  # 1
    (-131.1915, 8.75, None),
    (-506.2248, 1.17, 1.51823),
    (2.4845, 1.22, None),
    (-2.6167, 7.59, 1.52682),  # 5
    (18.0, 3.95, 1.49782),
    (-8.0827, 2.0, None),
    (22.381, 4.6, 1.43385),
    (-8.7079, 0.9, 1.61266),
    (18.0032, 4.2, 1.43385),  # 10
    (-19.026, 0.2, None),
    (13.0155, 6.7, 1.43385),
    (-11.2832, 0.9, 1.52682),
    (54.2889, 0.1, None),
    (16.2893, 2.7, 1.49782),  # 15
    (-125.7841, 0.1, None),
    (8.1504, 2.8, 1.49782),
    (18.3008, 0.1, None),
    (5.0303, 2.65, 1.603),
    (6.4596, 0.1, None),  # 20
    (2.3003, 2.7, 1.51823),
    (INF, 0.24, 1.51536),
    (INF, 0.17, 1.52216),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5978147A/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """From the last surface before the image plane."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
