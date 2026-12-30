"""Camera lens that sits inside an infrared lens, 26.6 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (36.79642, 1.36, 1.62004),  # 1
    (388.6092, 8.5, None),
    (-17.34062, 0.68, 1.48749),
    (16.56215, 6.084034, None),
    (-933.3208, 3.4, 1.58913),  # 5
    (-8.625559, 3.4, 1.78472),
    (-17.53535, 0.1, None),
    (47.34954, 3.0, 1.5168),
    (-22.6334, 1.0, None),
    (INF, 12.7, 1.5168),  # 10
    (INF, 23.55, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6870690B1/table-1c")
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
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
