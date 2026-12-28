"""US4277149A/embodiment-7: camera lens, 6 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.833, 0.065, (1.781, 44.5)),  # 1
    (7.3944, 0.0025, None),
    (0.4323, 0.0745, (1.7495, 50.1)),
    (0.6501, 0.03, None),
    (1.5467, 0.026, (1.7006, 30.1)),  # 5
    (0.3432, 0.09698, None),
    (INF, 0.10622, None),  # 7: stop
    (-0.2891, 0.026, (1.6398, 35.3)),
    (-1.6219, 0.085, (1.7545, 50.1)),
    (-0.3926, 0.0025, None),  # 10
    (13.83, 0.066, (1.6968, 55.5)),
    (-0.728, 0.8014, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4277149A/embodiment-7")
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
