"""US6317275B1/embodiment-1: camera lens, 9 elements, 148.5 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 148.5 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (112.539, 6.09, (1.60311, 60.7)),  # 1
    (1176.186, 0.2, None),
    (51.302, 6.43, (1.618, 63.4)),
    (98.325, 0.2, None),
    (40.185, 8.1, (1.618, 63.4)),  # 5
    (115.81, 3.45, (1.6398, 34.5)),
    (28.271, 9.07, None),
    (436.421, 3.13, (1.80518, 25.4)),
    (-296.144, 3.0, (1.65844, 50.9)),
    (62.204, 15.0, None),  # 10
    (INF, 8.24, None),  # 11: stop
    (-56.679, 3.0, (1.57501, 41.5)),
    (45.758, 7.49, (1.56883, 56.3)),
    (-62.358, 10.2, None),
    (104.769, 4.58, (1.72, 42)),  # 15
    (-1878.877, 75.54, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6317275B1/embodiment-1")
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
