"""US5557473A/embodiment-3: camera lens, 6 elements, 28.6 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 28.6 / 2.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (137.071, 3.0, (1.64831, 33.8)),  # 1
    (-4003.097, 0.2, None),
    (62.375, 2.0, (1.6516, 58.5)),
    (15.301, 21.1, None),
    (INF, 1.1, None),  # 5
    (26.626, 6.3, (1.79668, 45.4)),
    (-60.568, 1.4, None),
    (INF, 3.6, None),  # 8: stop
    (-26.792, 5.6, (1.7847, 26.1)),
    (33.729, 1.15, None),  # 10
    (-77.113, 2.2, (1.6968, 55.6)),
    (-22.209, 0.1, None),
    (84.648, 3.0, (1.713, 54)),
    (-47.047, 38.09, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5557473A/embodiment-3")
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
