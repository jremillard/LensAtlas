"""Double-pass Wynne-Dyson lens for flat panels, NA 0.2, the first pass, up to the intermediate image. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.4358  # um
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 15.173  # of the object

ROWS = [  # radius, thickness, index
    (INF, 120.1329, 1.665386),  # 1
    (INF, 26.1855, 1.529831),
    (-125.9625, 143.5505, 1.672503),
    (-280.7935, 727.8927, None),
    (-1010.6241, -727.8927, "mirror"),  # 5
    (-280.7935, -143.5505, 1.672503),
    (-125.9625, -26.1855, 1.529831),
    (INF, -101.7174, 1.665386),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5757469A/table-1")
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
out["magnification"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
