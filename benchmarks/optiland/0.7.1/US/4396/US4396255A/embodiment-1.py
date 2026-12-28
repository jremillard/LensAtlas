"""US4396255A/embodiment-1: camera lens, 6 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.072, 0.07, (1.72, 50.25)),  # 1
    (5.078, 0.002, None),
    (0.464, 0.033, (1.60729, 49.29)),
    (0.287, 0.043, None),
    (0.306, 0.089, (1.6825, 44.65)),  # 5
    (0.344, 0.116, None),
    (INF, 0.119, None),  # 7: stop
    (-0.327, 0.024, (1.76182, 26.55)),
    (-2.525, 0.008, None),
    (-1.446, 0.116, (1.726, 53.56)),  # 10
    (-0.387, 0.002, None),
    (4.976, 0.097, (1.757, 47.87)),
    (-0.826, 0.918, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4396255A/embodiment-1")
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
