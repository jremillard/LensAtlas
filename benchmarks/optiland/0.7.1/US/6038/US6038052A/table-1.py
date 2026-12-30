"""Document scanner lens with a flat mirror behind two lenses, 22.4 mm, magnification -0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 43.960521  # of the object

ROWS = [  # radius, thickness, index
    (9.600234, 1.561812, 1.80318),  # 1
    (-28.780036, 0.670771, None),
    (-13.466258, 0.520604, 1.64769),
    (13.145601, 0.702812, None),
    (INF, -0.702812, "mirror"),  # 5
    (13.145601, -0.520604, 1.64769),
    (-13.466258, -0.670771, None),
    (-28.780036, -1.561812, 1.80318),
    (9.600234, -37.492858, None),
    (INF, -0.7, 1.525),  # 10
    (INF, -1.09, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6038052A/table-1")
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
