"""US2536508A/example-1: camera lens, 5 elements, 100 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 100 / 1.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (69.14, 21.35, (1.6073, 49.2)),  # 1
    (-300.75, 10.66, None),
    (-83.76, 15.01, (1.7234, 38)),
    (-40.3, 7.9, (1.6483, 33.8)),
    (53.73, 14.15, None),  # 5
    (INF, 6.0, None),  # 6: stop
    (167.28, 11.84, (1.6204, 60.3)),
    (-167.28, 0.79, None),
    (120.11, 22.13, (1.6204, 60.3)),
    (-122.48, 69.0, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2536508A/example-1")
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
