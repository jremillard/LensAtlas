"""US7889432B2/example-4: microscope objective, 15 elements, 5 mm, NA 1.1. Optiland 0.7.1.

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
    (9.66837, 5.3162, 1.623741),  # 1
    (-16.39243, 4.07026, 1.603001),
    (6.01874, 3.70962, None),
    (-4.80935, 4.02871, 1.729157),
    (25.45622, 4.48166, 1.49782),  # 5
    (-6.87276, 0.10009, None),
    (-108.89642, 0.82118, 1.816),
    (52.38293, 5.63124, 1.433852),
    (-7.04219, 1.24092, 1.816),
    (-14.35077, 0.10004, None),  # 10
    (17.45342, 7.21342, 1.433852),
    (-11.843, 1.32984, 1.6968),
    (61.40744, 6.38679, 1.49782),
    (-14.49814, 0.1, None),
    (10.48606, 6.14763, 1.433852),  # 15
    (-18.08764, 0.80887, 1.83481),
    (46.75812, 0.10069, None),
    (11.98507, 2.9328, 1.64),
    (226.2951, 0.1, None),
    (4.97287, 4.5, 1.83481),  # 20
    (2.89879, 1.0, 1.458504),
    (INF, 0.8, 1.33255),
    (INF, 0.17, 1.52439),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7889432B2/example-4")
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
