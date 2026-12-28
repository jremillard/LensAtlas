"""US5517360A/example-1: microscope objective, 14 elements, 3 mm, NA 1.4. Optiland 0.7.1.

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
    (8.4836, 6.7011, 1.80518),  # 1
    (-270.3729, 2.0409, 1.74),
    (3.4631, 3.2, None),
    (-3.0648, 1.0, 1.6765),
    (8.8483, 5.734, 1.618),  # 5
    (-7.866, 0.15, None),
    (-145.8837, 3.1, 1.456),
    (-8.7662, 0.3, None),
    (37.6734, 1.0, 1.74),
    (16.9602, 6.5, 1.43875),  # 10
    (-6.4981, 1.0, 1.6765),
    (-25.511, 0.15, None),
    (17.4921, 4.5, 1.43875),
    (-18.9938, 1.0, 1.6134),
    (10.4406, 5.3, 1.497),  # 15
    (-11.0685, 0.3, None),
    (8.7588, 2.1418, 1.56907),
    (20.4857, 0.1, None),
    (3.2177, 3.84, 1.883),
    (1.8192, 0.6, 1.51633),  # 20
    (INF, 0.14, 1.51548),
    (INF, 0.17, 1.521),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5517360A/example-1")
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
