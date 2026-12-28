"""US2895379A/example-1: camera lens, 7 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.6462, 0.0867, (1.691, 54.8)),  # 1
    (2.7042, 0.001, None),
    (0.4829, 0.151, (1.691, 54.8)),
    (-0.8083, 0.1068, (1.7, 41.2)),
    (0.2576, 0.0267, None),  # 5
    (INF, 0.2857, None),  # 6: stop
    (-0.2992, 0.04, (1.648, 33.8)),
    (0.7178, 0.207, (1.691, 54.8)),
    (-0.5333, 0.001, None),
    (-7.1736, 0.09, (1.651, 58.6)),  # 10
    (-0.7853, 0.069, None),
    (0.996, 0.093, (1.651, 58.6)),
    (-3.3146, 0.424, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2895379A/example-1")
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
