"""US7586693B2/embodiment-1: telephoto lens, 14 elements, 392 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 392 / 2.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (285.3877, 16.0, (1.497, 81.6)),  # 1
    (-421.6575, 0.5051, None),
    (185.7245, 20.0, (1.49782, 82.5)),
    (-388.9697, 1.9992, None),
    (-352.9749, 6.5, (1.804, 46.6)),  # 5
    (364.9762, 131.1822, None),
    (80.7518, 4.5, (1.804, 46.6)),
    (53.4171, 19.0, (1.497, 81.6)),
    (-520.8937, 25.2481, None),
    (-333.5433, 2.7, (1.804, 46.6)),  # 10
    (66.1588, 6.6634, None),
    (-128.4998, 6.0, (1.84665, 23.8)),
    (-45.9588, 3.0, (1.48749, 70.2)),
    (95.7466, 23.0326, None),
    (INF, 8.0, None),  # 15: stop
    (126.1382, 5.3, (1.62041, 60.3)),
    (-120.3545, 3.0101, None),
    (-72.0893, 1.1, (1.80518, 25.4)),
    (-302.003, 4.2508, None),
    (104.2272, 4.7, (1.69679, 55.5)),  # 20
    (-174.5058, 5.025, None),
    (133.6799, 1.0, (1.804, 46.6)),
    (35.875, 9.5, (1.6398, 34.5)),
    (-106.0068, 1.2307, None),
    (-130.9244, 1.5, (1.78472, 25.7)),  # 25
    (127.2319, 4.457, None),
    (INF, 2.0, (1.51633, 64.1)),
    (INF, 74.7298, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7586693B2/embodiment-1")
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
