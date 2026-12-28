"""US8547645B2/embodiment-1: camera lens, 8 elements, 58.6 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 58.6 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (51.415, 4.78, (1.7725, 49.6)),  # 1
    (622.841, 0.1, None),
    (26.687, 5.0, (1.734, 51.1)),
    (43.309, 3.339, None),
    (87.868, 2.0, (1.69895, 30.1)),  # 5
    (19.416, 8.3878, None),
    (INF, 3.75, None),  # 7: stop
    (-21.047, 1.2, (1.72825, 28.3)),
    (39.981, 7.92, (1.8061, 33.3)),
    (-31.28, 0.1, None),  # 10
    (INF, 3.0, (1.83481, 42.7)),
    (-62.328, 1.05, None),
    (INF, 3.5, (1.8042, 46.5)),
    (-50.854, 1.663, None),
    (-44.358, 1.2, (1.72825, 28.3)),  # 15
    (-126.89, 33.2895, None),
    (INF, 3.7, (1.5168, 64.2)),
    (INF, 1.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8547645B2/embodiment-1")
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
