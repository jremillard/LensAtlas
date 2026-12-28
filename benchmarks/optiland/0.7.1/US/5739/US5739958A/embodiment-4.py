"""US5739958A/embodiment-4: microscope objective, 13 elements, 3 mm, NA 0.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.2

ROWS = [  # radius, thickness, index
    (64.1774, 2.0, 1.80518),  # 1
    (-5.0231, 1.0, 1.6765),
    (9.535, 5.2221, None),
    (-3.0054, 3.1462, 1.50847),
    (7.7479, 6.4566, 1.497),  # 5
    (-7.0957, 0.2, None),
    (25.0641, 1.0, 1.7865),
    (9.2156, 4.8, 1.43875),
    (-10.7969, 1.1, 1.6134),
    (-19.0855, 1.9182, None),  # 10
    (17.0558, 3.3, 1.497),
    (-33.8588, 1.0, 1.6134),
    (19.7362, 2.7, 1.43875),
    (-95.3605, 2.3509, None),
    (8.912, 4.5, 1.43875),  # 15
    (-15.3942, 1.0, 1.6445),
    (-51.104, 0.2, None),
    (5.5705, 2.0003, 1.7865),
    (11.7635, 3.28, None),
    (INF, 1.2, 1.59108),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5739958A/embodiment-4")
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
