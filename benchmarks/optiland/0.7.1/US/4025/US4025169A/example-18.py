"""Camera lens, 12 elements, 1 mm, f/1.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (3.17554, 0.147782, 1.744),  # 1
    (1.72019, 0.373225, None),
    (5.39546, 0.683184, 1.744),
    (-1.82276, 0.1325, 1.72293),
    (-6.47118, 0.186613, None),  # 5
    (2.19333, 0.114355, 1.78831),
    (0.96524, 0.615604, None),
    (-1.51067, 1.206328, 1.5677),
    (-2.27995, 0.589354, None),
    (76.89089, 0.378144, 1.58215),  # 10
    (-4.93095, 0.054395, None),
    (1.94227, 0.672095, 1.76302),
    (-13.11638, 0.276209, None),
    (-6.06972, 0.092661, 1.84666),
    (1.73584, 0.300766, None),  # 15
    (-17.50515, 0.09004, 1.81003),
    (1.63509, 0.575886, 1.68714),
    (-3.44805, 0.002056, None),
    (3.83796, 0.27129, 1.69782),
    (-7.65103, 0.00254, None),  # 20
    (2.20451, 0.291411, 1.6289),
    (INF, 1.5725, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4025169A/example-18")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
