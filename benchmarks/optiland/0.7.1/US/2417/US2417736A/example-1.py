"""US2417736A/example-1: camera lens, 5 elements, 1 mm, f/6.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1 / 6.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.3339, 0.0421, (1.613, 57.6)),  # 1
    (-0.3131, 0.018, (1.53, 51.9)),
    (1.848, 0.0601, None),
    (-0.3316, 0.018, (1.547, 45.7)),
    (0.3131, 0.03909, None),  # 5
    (INF, 0.02601, None),  # 6: stop
    (INF, 0.015, (1.547, 45.7)),
    (0.2672, 0.0301, (1.613, 57.6)),
    (-0.3181, 0.897, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2417736A/example-1")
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
