"""US4621909A/embodiment-3: camera lens, 7 elements, 51.61 mm, f/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 51.61 / 1.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (47.07, 5.3, (1.79668, 45.5)),  # 1
    (184.282, 0.6, None),
    (29.92, 7.15, (1.79631, 41)),
    (50.5, 2.0, None),
    (60.5, 1.0, (1.71736, 29.5)),  # 5
    (17.728, 9.9, None),
    (INF, 7.7, None),  # 7: stop
    (-17.5, 1.3, (1.7552, 27.6)),
    (1000, 8.45, (1.77279, 49.4)),
    (-28, 0.1, None),  # 10
    (-142, 6.8, (1.77279, 49.4)),
    (-35.94, 0.516, None),
    (92, 3.3, (1.7443, 49.5)),
    (-277.852, 38.049, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4621909A/embodiment-3")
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
