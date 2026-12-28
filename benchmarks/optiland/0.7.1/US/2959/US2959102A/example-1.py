"""US2959102A/example-1: camera lens, 7 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6  # the stop is behind it, no result depends on that
EPD = 1 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.5842, 0.0795, (1.6935, 53.5)),  # 1
    (1.3333, 0.002, None),
    (0.4094, 0.106, (1.6935, 53.5)),
    (3.1211, 0.022, (1.6083, 39.58)),
    (0.2587, 0.2904, None),  # 5
    (-0.2351, 0.022, (1.7003, 30.28)),  # 6: stop
    (-0.7194, 0.0854, (1.6935, 53.5)),
    (-0.2901, 0.002, None),
    (-1.0341, 0.051, (1.6935, 53.5)),
    (-0.6757, 0.002, None),  # 10
    (4.223, 0.06, (1.6935, 53.5)),
    (-1.5925, 0.7017, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2959102A/example-1")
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
