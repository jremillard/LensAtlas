"""US7023628B1/embodiment-1: fisheye lens, 6 elements, 1.68 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.68 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.99, 1.0, (1.91, 35.47)),  # 1
    (4.15, 1.98, None),
    (17.42, 0.8, (1.816, 46.61)),
    (3.07, 5.32, None),
    (6.26, 1.14, (1.917, 21.51)),  # 5
    (39.78, 1.56, None),
    (INF, 0.62, None),  # 7: stop
    (9.81, 1.82, (1.729, 54.67)),
    (-2.2, 0.4, (1.917, 21.51)),
    (-6.95, 0.06, None),  # 10
    (45.11, 1.03, (1.64, 60.15)),
    (-10.04, 3.5, None),
    (INF, 0.4, (1.516, 64.17)),
    (INF, 0.55, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7023628B1/embodiment-1")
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
