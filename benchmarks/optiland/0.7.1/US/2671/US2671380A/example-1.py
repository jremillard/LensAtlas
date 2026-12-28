"""US2671380A/example-1: camera lens, 8 elements, 1 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 1 / 3.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.5108, 0.0493, (1.613, 57.3)),  # 1
    (1.217, 0.0041, None),
    (0.2453, 0.1297, (1.516, 64)),
    (0.1672, 0.0616, None),
    (INF, 0.0205, (1.596, 39.2)),  # 5
    (0.1416, 0.0534, (1.613, 58.6)),
    (INF, 0.02317, None),
    (INF, 0.03023, None),  # 8: stop
    (INF, 0.0493, (1.613, 58.6)),
    (-0.2415, 0.0246, (1.596, 39.2)),  # 10
    (INF, 0.0657, None),
    (-0.1871, 0.0848, (1.516, 64)),
    (-0.2253, 0.0144, None),
    (-3.7296, 0.0534, (1.606, 43.9)),
    (-0.5852, 0.606, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2671380A/example-1")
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
