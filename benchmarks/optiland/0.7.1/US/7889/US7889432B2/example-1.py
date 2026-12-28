"""US7889432B2/example-1: microscope objective, 17 elements, 5 mm, NA 1.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 11

ROWS = [  # radius, thickness, index
    (10.5764, 3.7, 1.65412),  # 1
    (-62.41, 4.2, 1.603),
    (6.7892, 3.7, None),
    (-5.8298, 3.7, 1.72916),
    (-136.4169, 4.8, 1.49782),  # 5
    (-8.2812, 0.2, None),
    (-33.6538, 1.0, 1.6516),
    (30.013, 4.9, 1.43385),
    (-12.1848, 1.2, 1.72916),
    (-18.597, 0.6, None),  # 10
    (22.1706, 5.3, 1.43425),
    (-13.6514, 1.0, 1.816),
    (60.1991, 3.0, 1.49782),
    (-33.0211, 0.15, None),
    (20.8331, 7.8, 1.43425),  # 15
    (-13.7427, 1.0, 1.72916),
    (-31.7086, 0.15, None),
    (15.2912, 7.7, 1.49782),
    (-13.4779, 1.0, 1.51742),
    (-130.1706, 0.15, None),  # 20
    (7.9243, 3.1, 1.49782),
    (13.2217, 0.1, None),
    (4.5075, 4.1, 1.816),
    (1.8603, 0.8, 1.4585),
    (INF, 0.8, 1.33255),  # 25
    (INF, 0.17, 1.52439),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7889432B2/example-1")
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
