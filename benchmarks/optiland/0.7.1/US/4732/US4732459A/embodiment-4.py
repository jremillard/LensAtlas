"""US4732459A/embodiment-4: camera lens, 11 elements, 300 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 300 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (443.373, 14.5, (1.49782, 82.3)),  # 1
    (-745.663, 0.5, None),
    (235.41, 21.0, (1.49782, 82.3)),
    (-599.816, 6.85, None),
    (-527.848, 6.0, (1.7495, 35.2)),  # 5
    (473.787, 1.7, None),
    (176.9, 15.0, (1.49782, 82.3)),
    (558.189, 102.701, None),
    (749.672, 8.0, (1.79504, 28.6)),
    (-189.496, 3.65, (1.51454, 54.6)),  # 10
    (125.271, 12.0, None),
    (-148.765, 4.8, (1.4645, 65.8)),
    (97.985, 27.39, None),
    (INF, 0.998, None),  # 14: stop
    (-1754.216, 1.5, (1.68893, 31.1)),  # 15
    (110, 7.75, (1.6935, 53.8)),
    (-317.94, 2.0, None),
    (169.454, 2.4, (1.69895, 30.1)),
    (113.525, 8.0, (1.6968, 55.6)),
    (-254.06, 112.223, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4732459A/embodiment-4")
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
