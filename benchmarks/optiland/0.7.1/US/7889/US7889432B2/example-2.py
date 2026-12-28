"""US7889432B2/example-2: microscope objective, 16 elements, 5 mm, NA 1.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 11.5

ROWS = [  # radius, thickness, index
    (10.1886, 3.5, 1.8044),  # 1
    (-36.3621, 2.4, 1.6516),
    (6.0286, 3.7, None),
    (-5.7001, 4.9, 1.6968),
    (100.8951, 5.0, 1.49782),  # 5
    (-8.8639, 0.15, None),
    (-27.7207, 1.0, 1.816),
    (36.1556, 5.3, 1.43425),
    (-12.105, 1.2, 1.56384),
    (-15.2914, 0.6, None),  # 10
    (19.379, 7.7, 1.43385),
    (-14.2255, 1.0, 1.816),
    (-117.3791, 0.15, None),
    (20.324, 7.6, 1.43425),
    (-16.8679, 1.0, 1.7432),  # 15
    (-38.1788, 0.2, None),
    (16.8775, 8.4, 1.49782),
    (-13.6111, 1.0, 1.51742),
    (-197.105, 0.15, None),
    (7.9348, 3.1, 1.49782),  # 20
    (14.2897, 0.15, None),
    (4.5203, 4.2, 1.83481),
    (1.801, 0.85, 1.4585),
    (INF, 0.63, 1.33255),
    (INF, 0.17, 1.52439),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7889432B2/example-2")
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
