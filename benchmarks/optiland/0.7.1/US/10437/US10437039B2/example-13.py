"""Camera lens, 5 elements, f/3.049. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 7
EPD = 0.032  # no value depends on it
DISTANCE = 12.7  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.3589, 1.88815),  # 1
    (0.6676, 0.3596, None),
    (INF, 0.0431, None),
    (INF, 0.5975, None),
    (56.6651, 0.5606, 1.88815),  # 5
    (-2.1468, 0.1961, None),
    (INF, 0.0405, None),
    (INF, 0.7367, 1.83932),
    (-2.2285, 0.158, None),
    (3.4892, 0.8614, 1.73234),  # 10
    (-0.8879, 0.3015, 1.93429),
    (-3.0066, 0.1233, None),
    (INF, 0.3511, 1.51564),
    (INF, 0.1183, None),
    (INF, 0.6556, 1.51825),  # 15
    (INF, 0.437, 1.6135),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10437039B2/example-13")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
