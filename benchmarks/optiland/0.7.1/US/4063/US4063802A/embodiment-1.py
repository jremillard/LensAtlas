"""US4063802A/embodiment-1: camera lens, 5 elements, 100 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 2.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (59.514, 7.34, (1.72, 50.25)),  # 1
    (387.226, 0.18, None),
    (31.522, 12.26, (1.623, 58.14)),
    (64.95, 4.1, None),
    (145.777, 1.65, (1.7847, 25.71)),  # 5
    (21.474, 10.0, None),
    (INF, 10.05, None),  # 7: stop
    (174.254, 8.94, (1.7, 48.08)),
    (-21.424, 1.06, (1.583, 59.36)),
    (-163.873, 51.807, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4063802A/embodiment-1")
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
