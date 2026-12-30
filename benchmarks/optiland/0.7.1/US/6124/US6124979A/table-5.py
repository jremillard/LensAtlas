"""Wide projection lens for a liquid crystal television, 21.8 mm, F/1.37, table 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.545  # um
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (11.441268, 9.0499234e-06, -5.6201905e-09, 3.1693155e-12, -1.2049016e-15),
    2: (1.2263718, 8.3923887e-06, -4.0407251e-09, -1.1534393e-12, 6.1877154e-16),
    18: (62.173401, -1.4569459e-05, 9.4866586e-09, 1.2774174e-12, -3.626724e-15),
    19: (-0.54561371, 3.2846974e-06, 7.9516838e-09, -4.9922046e-12, 5.0510184e-16),
    20: (-3.1018276, 3.4424069e-05, -5.1272441e-08, 5.1093518e-11, -3.1473061e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (147.96, 4.55, 1.49345),  # 1
    (86.767, 8.4469, None),
    (44.842, 3.0, 1.51877),
    (21.182, 21.0, None),
    (30.878, 3.0, 1.51877),  # 5
    (20.7, 9.7495, None),
    (-53.871, 2.7, 1.51877),
    (500.0, 1.1884, None),
    (43.164, 5.7, 1.8553),
    (-750.0, 1.0794, None),  # 10
    (2500.0, 4.9, 1.83945),
    (-46.069, 8.9167, None),
    (-27.0, 3.0, 1.8553),
    (30.5, 18.0, 1.69988),
    (-39.041, 1.5745, None),  # 15
    (54.386, 17.5, 1.62293),
    (-100.0, 6.7988, None),
    (250.0, 8.7, 1.49345),
    (-39.0, 12.534, None),
    (-49.0, 3.3, 1.49345),  # 20
    (210.0, 0.0, 1.44712),
    (INF, 12.85, 1.44712),
    (INF, 0.8, 1.46624),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6124979A/table-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
