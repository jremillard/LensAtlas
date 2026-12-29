"""US5438455A/embodiment-1: camera lens, 10 elements, 392.007 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 392.007 / 2.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (198.753, 19.7, (1.49782, 82.6)),  # 1
    (-543.38, 0.1, None),
    (165.419, 16.7, (1.49782, 82.6)),
    (-2363.7, 3.3, None),
    (-810.41, 6.5, (1.7495, 35.2)),  # 5
    (369.129, 71.3, None),
    (155.231, 4.5, (1.6968, 55.6)),
    (61.012, 17.5, (1.59319, 67.9)),
    (286.104, 8.2485, None),
    (-308.425, 4.5, (1.5168, 64.1)),  # 10
    (121.973, 10.35912, None),
    (INF, 9.44088, None),  # 12: stop
    (-283.082, 7.0, (1.84666, 23.8)),
    (-84.3, 4.0, (1.53172, 49.1)),
    (97.213, 23.0326, None),  # 15
    (138.856, 10.2, (1.49782, 82.6)),
    (-80.085, 5.0, (1.68893, 31.1)),
    (-130.842, 46.34, None),
    (INF, 2.0, (1.5168, 64.1)),
    (INF, 104.5069, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5438455A/embodiment-1")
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
