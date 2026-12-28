"""US20040136095A1/embodiment-1: camera lens, 11 elements, 35.76 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 35.76 / 3.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (60.773, 8.08, (1.7433, 49.2)),  # 1
    (145.341, 0.15, None),
    (50.635, 2.44, (1.84666, 23.8)),
    (21.362, 6.71, None),
    (50.584, 2.04, (1.834, 37.3)),  # 5
    (22.224, 7.08, None),
    (-71.429, 20.95, (1.48749, 70.4)),
    (-50.034, 0.2, None),
    (66.905, 1.33, (1.713, 53.9)),
    (28.05, 0.18, None),  # 10
    (31.476, 17.17, (1.80518, 25.4)),
    (199.466, 3.25, None),
    (INF, 4.9, None),  # 13: stop
    (-61.313, 7.41, (1.51742, 52.2)),
    (-29.147, 7.82, None),  # 15
    (67.765, 10.22, (1.834, 37.3)),
    (29.528, 16.64, (1.497, 81.5)),
    (-21.25, 0.07, None),
    (-21.658, 2.13, (1.84666, 23.9)),
    (-39.582, 0.2, None),  # 20
    (-55.071, 4.18, (1.48749, 70.4)),
    (-41.535, 61.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US20040136095A1/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
