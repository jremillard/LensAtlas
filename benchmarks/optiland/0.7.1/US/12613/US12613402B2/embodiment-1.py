"""US12613402B2/embodiment-1: microscope objective, 6 elements, 40.014 mm, NA 0.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 11.2039

ROWS = [  # radius, thickness, index
    (INF, 5.46, None),  # 1
    (51.81, 5.2, 1.6584),
    (-28.94, 1.27, None),
    (-15.58, 3.9, 1.5168),
    (15.58, 3.29, None),  # 5
    (397.44, 9.6, 1.497),
    (-12.82, 0.5, None),
    (29.44, 4.87, 1.497),
    (-29.44, 1.91, None),
    (-13.37, 1.8, 1.7433),  # 10
    (17.82, 2.24, None),
    (32.35, 9.48, 1.497),
    (-12.82, 42.98, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12613402B2/embodiment-1")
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
