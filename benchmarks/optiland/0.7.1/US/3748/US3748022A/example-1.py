"""US3748022A/example-1: camera lens, 9 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 1 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-5.776, 0.0975, (1.697, 48.5)),  # 1
    (-3.231, 0.0028, None),
    (1.816, 0.0418, (1.51633, 64)),
    (0.4944, 0.3462, None),
    (-0.9749, 0.0972, (1.70154, 41.1)),  # 5
    (-1.082, 0.0029, None),
    (1.072, 0.096, (1.7, 48)),
    (15.83, 0.0419, None),
    (1.333, 0.289, (1.7737, 49.2)),
    (124.1, 0.05267, None),  # 10
    (INF, 0.10143, None),  # 11: stop
    (-3.877, 0.0279, (1.76182, 26.5)),
    (0.8554, 0.0905, None),
    (-1.17, 0.028, (1.80518, 25.4)),
    (13.96, 0.1226, (1.7737, 49.2)),  # 15
    (-0.6989, 0.0029, None),
    (1.97, 0.0827, (1.8061, 40.8)),
    (-3.278, 1.1066, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3748022A/example-1")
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
