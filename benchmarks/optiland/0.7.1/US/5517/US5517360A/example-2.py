"""US5517360A/example-2: microscope objective, 14 elements, 3 mm, NA 1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 8.4

ROWS = [  # radius, thickness, index
    (8.5494, 6.7611, 1.80518),  # 1
    (INF, 2.0626, 1.74),
    (3.3876, 3.2, None),
    (-3.0966, 1.0, 1.6445),
    (7.8434, 5.7117, 1.618),  # 5
    (-7.3814, 0.15, None),
    (-676.3617, 3.1, 1.43875),
    (-9.6642, 0.3, None),
    (39.1279, 1.1, 1.74),
    (14.2468, 6.5, 1.43875),  # 10
    (-6.6345, 1.0, 1.6765),
    (-23.3833, 0.15, None),
    (17.78, 4.4, 1.43875),
    (-14.171, 1.0, 1.6134),
    (11.1093, 5.3, 1.497),  # 15
    (-11.2374, 0.3, None),
    (10.369, 2.1703, 1.56907),
    (52.2796, 0.1, None),
    (3.2023, 3.84, 1.883),
    (1.6667, 0.6, 1.51633),  # 20
    (INF, 0.14, 1.51548),
    (INF, 0.17, 1.521),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5517360A/example-2")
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
