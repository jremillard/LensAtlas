"""US4333714A/table-1: camera lens, 7 elements, 28 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 28 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (61.85, 3.08, (1.564, 60.8)),  # 1
    (525.96, 0.2, None),
    (43.704, 2.0, (1.658, 57.3)),
    (10.686, 13.51, None),
    (27.96, 5.0, (1.723, 38)),  # 5
    (-88.64, 1.38, None),
    (-51.1, 4.0, (1.613, 58.6)),
    (-19.674, 0.22, None),
    (INF, 4.0, None),  # 9: stop
    (-15.412, 1.5, (1.785, 26.1)),  # 10
    (56.41, 0.85, None),
    (-71.028, 2.6, (1.72, 50.3)),
    (-17.375, 0.2, None),
    (-239.3, 2.46, (1.697, 55.5)),
    (-26.573, 39.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4333714A/table-1")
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
