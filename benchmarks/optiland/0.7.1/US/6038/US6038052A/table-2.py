"""Document scanner lens with a mirror on the back of its second lens, 22.4 mm, magnification -0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it
DISTANCE = 43.9605  # of the object

ROWS = [  # radius, thickness, index
    (11.06499, 3.123, 1.53172),  # 1
    (-50.04128, 0.3793, None),
    (-12.45649, 0.75, 1.64769),
    (-105.641, -0.75, "mirror"),
    (-12.45649, -0.3793, None),  # 5
    (-50.04128, -3.123, 1.53172),
    (11.06499, -37.44111, None),
    (INF, -0.7, 1.5249),
    (INF, -1.09, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6038052A/table-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["mag"] = magnification(lens)
print(json.dumps(out))
