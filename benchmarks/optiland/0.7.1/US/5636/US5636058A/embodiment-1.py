"""US5636058A/embodiment-1: microscope objective, 13 elements, 1.33 mm, NA 0.95. Optiland 0.7.1.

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
    (-10.19, 2.0, 1.7481),  # 1
    (-3.26, 1.0, 1.58913),
    (4.25, 7.0, None),
    (-146.43, 3.4, 1.67025),
    (5.25, 3.0, 1.78472),  # 5
    (-874.78, 0.5, None),
    (164.01, 4.5, 1.49782),
    (-4.62, 1.1, 1.68893),
    (-16.37, 0.1, None),
    (17.5, 4.8, 1.49782),  # 10
    (-6.68, 1.1, 1.61266),
    (-26.72, 0.1, None),
    (8.06, 5.0, 1.49782),
    (-10.65, 1.0, 1.79504),
    (-704.79, 0.1, None),  # 15
    (9.86, 2.3, 1.43388),
    (235.08, 0.05, None),
    (4.8, 2.0, 1.43388),
    (6.92, 0.05, None),
    (2.38, 2.49, 1.76684),  # 20
    (2.1, 0.4, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5636058A/embodiment-1")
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
