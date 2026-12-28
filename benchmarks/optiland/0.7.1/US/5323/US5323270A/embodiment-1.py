"""US5323270A/embodiment-1: camera lens, 8 elements, 392 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 392 / 3.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (198.577, 13.0, (1.49782, 82.6)),  # 1
    (-550.482, 1.0, None),
    (131.746, 16.6, (1.49782, 82.6)),
    (-1037.798, 7.56, None),
    (-555.893, 5.2, (1.75692, 31.6)),  # 5
    (304.686, 41.13, None),
    (245.724, 3.5, (1.49782, 82.6)),
    (551.583, 37.3781, None),
    (-1528.622, 5.7, (1.6727, 32.2)),  # 9: stop
    (-100.624, 2.5, (1.5168, 64.1)),  # 10
    (130.475, 3.85, None),
    (-200.681, 2.5, (1.56384, 60.7)),
    (81.646, 18.41, None),
    (378.614, 5.7, (1.49782, 82.6)),
    (-97.258, 56.5, None),  # 15
    (INF, 2.0, (1.5168, 64.1)),
    (INF, 96.5, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5323270A/embodiment-1")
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
