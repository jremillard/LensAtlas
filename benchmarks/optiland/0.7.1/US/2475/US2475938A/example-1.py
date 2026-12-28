"""US2475938A/example-1: camera lens, 6 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 100 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (56, 6.9, (1.744, 45.8)),  # 1
    (267, 0.2, None),
    (40.8, 4.9, (1.617, 55)),
    (58.3, 3.3, (1.617, 36.6)),
    (25.8, 2.9, None),  # 5
    (INF, 3.0, None),  # 6: stop
    (-24.2, 3.3, (1.617, 36.6)),
    (72.5, 4.9, (1.617, 55)),
    (-40, 0.2, None),
    (-114, 6.9, (1.744, 45.8)),  # 10
    (-39, 89.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2475938A/example-1")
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
