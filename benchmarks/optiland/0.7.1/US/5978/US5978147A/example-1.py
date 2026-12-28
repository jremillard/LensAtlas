"""US5978147A/example-1: microscope objective, 13 elements, 2 mm, NA 1.3. Optiland 0.7.1.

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
    (12.6101, 1.75, 1.57501),  # 1
    (-63.011, 6.9, None),
    (-136.255, 1.0, 1.51823),
    (2.4297, 1.95, None),
    (-2.8018, 7.65, 1.52682),  # 5
    (29.51, 4.1, 1.49782),
    (-8.2497, 2.0, None),
    (28.095, 4.35, 1.43385),
    (-10.7507, 0.9, 1.61266),
    (14.7404, 4.85, 1.43385),  # 10
    (-21.1997, 0.2, None),
    (15.3747, 7.2, 1.43385),
    (-11.8003, 0.9, 1.52682),
    (849.83, 0.15, None),
    (16.2608, 3.55, 1.49782),  # 15
    (-81.535, 0.15, None),
    (8.2704, 3.1, 1.49782),
    (17.0995, 0.1, None),
    (4.6102, 2.8, 1.49782),
    (5.4502, 0.1, None),  # 20
    (2.4297, 2.65, 1.51823),
    (INF, 0.24, 1.51536),
    (INF, 0.17, 1.52216),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5978147A/example-1")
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
