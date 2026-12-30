"""Endoscope objective, 9 elements, 1 mm, f/3.9344. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it
DISTANCE = 22.0695  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.0736, 1.7682),  # 1
    (INF, 0.4414, 1.883),
    (1.792, 1.8538, None),
    (INF, 0.5885, 1.494),
    (INF, 0.4414, None),  # 5
    (-10.8567, 0.515, 1.883),
    (2.0319, 2.3541, 1.84666),
    (INF, 0.9269, None),
    (2.1246, 1.0299, 1.48749),
    (2.1849, 1.7508, None),  # 10
    (INF, 0.0883, None),
    (3.8563, 1.1182, 1.63854),
    (-1.6508, 0.4414, 1.883),
    (INF, 0.7209, 1.69895),
    (-3.4414, 0.0441, None),  # 15
    (6.8607, 1.0593, 1.48749),
    (-3.5885, 0.5002, 1.95906),
    (-6.4384, 0.5468, None),
    (INF, 0.1471, 2.2089),
    (INF, 0.2943, 1.51633),  # 20
    (INF, 0.3604, None),
    (INF, 2.0789, 1.63854),
    (INF, 0.0207, 1.51975),
    (INF, 1.9378, 1.63854),
    (INF, 1.1742, 1.63854),  # 25
    (INF, 0.0177, 1.51975),
    (INF, 0.515, 1.5051),
    (INF, 0.0, None),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12306394B2/example-3")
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
