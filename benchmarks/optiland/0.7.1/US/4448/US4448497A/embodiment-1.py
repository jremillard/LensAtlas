"""US4448497A/embodiment-1: camera lens, 7 elements, 100 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 1.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (78.36, 9.8837, (1.79668, 45.5)),  # 1
    (469.477, 0.1938, None),
    (50.297, 9.1085, (1.77279, 49.4)),
    (74.376, 2.9457, None),
    (138.143, 2.3256, (1.6727, 32.2)),  # 5
    (34.326, 15.31, None),
    (INF, 13.7598, None),  # 7: stop
    (-34.407, 1.938, (1.74, 28.3)),
    (-2906.977, 12.4031, (1.77279, 49.4)),
    (-59.047, 0.3876, None),  # 10
    (-150.021, 8.3333, (1.78797, 47.5)),
    (-57.89, 0.1938, None),
    (284.63, 5.0388, (1.78797, 47.5)),
    (-253.217, 74.1, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4448497A/embodiment-1")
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
