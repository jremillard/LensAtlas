"""US4550987A/example-1: camera lens, 6 elements, 100 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 100 / 4

ROWS = [  # radius, thickness, (index, Abbe number)
    (35.906, 3.16, (1.51633, 64.1)),  # 1
    (743.002, 1.01, None),
    (-195.959, 1.13, (1.76182, 26.6)),
    (115.403, 0.05, None),
    (28.295, 2.91, (1.51633, 64.1)),  # 5
    (77.569, 23.12, None),
    (33.415, 1.46, (1.51633, 64.1)),
    (70.853, 1.092, None),
    (INF, 9.548, None),  # 9: stop
    (-17.946, 0.92, (1.744, 44.7)),  # 10
    (29.599, 1.51, None),
    (35.016, 1.82, (1.64769, 33.8)),
    (-35.016, 32.5, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4550987A/example-1")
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
