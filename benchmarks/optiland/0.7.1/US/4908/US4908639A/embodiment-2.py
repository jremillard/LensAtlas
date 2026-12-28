"""US4908639A/embodiment-2: telephoto lens, 7 elements, 135 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 135 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (58, 14.5, (1.620409, 60.14)),  # 1
    (-569.905, 3.0, (1.648311, 33.75)),
    (897.932, 10.0, None),
    (44.435, 8.0, (1.713, 53.93)),
    (100.005, 2.6, None),  # 5
    (626.47, 3.0, (1.749501, 35.19)),
    (32.305, 9.11, None),
    (INF, 28.1782, None),  # 8: stop
    (-40.174, 3.0, (1.68893, 31.08)),
    (-2506.608, 7.0, None),  # 10
    (-412.962, 5.0, (1.76684, 46.8)),
    (-58.526, 0.2, None),
    (165.943, 4.0, (1.796681, 45.37)),
    (-136.822, 61.145, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4908639A/embodiment-2")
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
