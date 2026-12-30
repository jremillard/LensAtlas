"""Water immersion microscope objective, 25x, NA 1.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.36  # no value depends on it

ROWS = [  # radius, thickness, index
    (27.2713, 3.8, 1.673),  # 1
    (-74.109, 7.2144, None),
    (23.5, 2.2003, 1.61336),
    (9.2205, 4.0132, None),
    (-6.1297, 2.1608, 1.741),  # 5
    (35.0452, 10.2751, 1.497),
    (-10.096, 1.2027, None),
    (26.2738, 1.9033, 1.72916),
    (11.2095, 9.8713, 1.43875),
    (-13.6516, 1.8974, 1.61336),  # 10
    (-53.4526, 0.5958, None),
    (18.9286, 5.3826, 1.43875),
    (INF, 2.1075, 1.673),
    (13.5584, 7.9936, 1.497),
    (-35.866, 0.5476, None),  # 15
    (17.8511, 5.0, 1.56907),
    (-75.6448, 0.6255, None),
    (7.0345, 6.3714, 1.7725),
    (5.1557, 0.92, 1.45852),
    (INF, 1.8048, 1.33422),  # 20
    (INF, 0.3, 1.36),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7869132B2/embodiment-5")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
