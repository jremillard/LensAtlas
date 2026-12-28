"""US6115188A/example-24: telephoto lens, 15 elements, 490.56 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 490.56 / 4.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 5.0, (1.51633, 64.1)),  # 1
    (INF, 1.5, None),
    (239.798, 14.3, (1.496999, 81.5)),
    (-585.8, 48.85, None),
    (117.916, 14.4, (1.496999, 81.5)),  # 5
    (-4012.478, 1.78, None),
    (-597.656, 5.0, (1.834807, 42.7)),
    (193.601, 19.16, None),
    (98.885, 13.8, (1.43387, 95.1)),
    (-2042.619, 1.5, None),  # 10
    (69.144, 8.0, (1.51633, 64.1)),
    (52.129, 20.52, None),
    (734.785, 4.0, (1.805181, 25.4)),
    (-217.95, 3.0, (1.834807, 42.7)),
    (138.354, 93.55, None),  # 15
    (INF, 17.65, None),  # 16: stop
    (164.033, 1.7, (1.846658, 23.9)),
    (44.438, 5.4, (1.834807, 42.7)),
    (-496.476, 1.5, None),
    (95.332, 3.3, (1.846658, 23.9)),  # 20
    (-205.46, 1.6, (1.6779, 55.3)),
    (38.854, 4.45, None),
    (-96.365, 1.7, (1.733997, 51.5)),
    (96.367, 3.23, None),
    (143.981, 4.0, (1.696797, 55.5)),  # 25
    (-389.655, 0.3, None),
    (62.574, 7.6, (1.517417, 52.4)),
    (-62.574, 1.8, (1.72, 43.7)),
    (-235.693, 30.0, None),
    (INF, 2.2, (1.51633, 64.1)),  # 30
    (INF, 70.28, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6115188A/example-24")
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
