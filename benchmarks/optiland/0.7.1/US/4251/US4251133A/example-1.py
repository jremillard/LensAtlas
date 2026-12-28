"""US4251133A/example-1: camera lens, 6 elements, 1 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1 / 4

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.1419, 0.0374, (1.51633, 64.1)),  # 1
    (-0.3945, 0.0319, None),
    (-0.3455, 0.0152, (1.7552, 27.5)),
    (-0.8908, 0.0011, None),
    (0.299, 0.0327, (1.51633, 64.1)),  # 5
    (2.8154, 0.2173, None),
    (0.0879, 0.0117, (1.58913, 61.1)),
    (0.0795, 0.0507, None),
    (0.346, 0.0075, (1.7552, 27.5)),  # 9: stop
    (INF, 0.0061, (1.713, 53.9)),  # 10
    (0.1777, 0.3829, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4251133A/example-1")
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
