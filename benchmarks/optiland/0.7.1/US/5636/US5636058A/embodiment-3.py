"""US5636058A/embodiment-3: microscope objective, 13 elements, 1.33 mm, NA 0.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 2.527

ROWS = [  # radius, thickness, index
    (-10.64, 2.0, 1.7481),  # 1
    (-3.31, 1.0, 1.58913),
    (4.23, 7.0, None),
    (-50.0, 3.4, 1.67025),
    (5.4, 3.0, 1.78472),  # 5
    (-773.81, 0.5, None),
    (-3165.5, 4.5, 1.49782),
    (-4.68, 1.1, 1.68893),
    (-12.94, 0.1, None),
    (14.73, 4.8, 1.49782),  # 10
    (-7.39, 1.1, 1.61266),
    (-53.77, 0.1, None),
    (8.11, 5.0, 1.49782),
    (-10.8, 1.0, 1.79504),
    (300.34, 0.1, None),  # 15
    (9.25, 2.3, 1.43388),
    (86.06, 0.05, None),
    (4.71, 2.0, 1.43388),
    (7.06, 0.05, None),
    (2.38, 2.49, 1.76684),  # 20
    (2.1, 0.4, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5636058A/embodiment-3")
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
