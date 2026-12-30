"""Camera lens, 8 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.8977, 0.1225, 1.6779),  # 1
    (5.2068, 0.0041, None),
    (0.7366, 0.0408, 1.64769),
    (0.3791, 0.1715, None),
    (3.9624, 0.0408, 1.64),  # 5
    (0.5257, 0.0978, None),
    (0.8522, 0.5321, 1.80518),
    (9.0447, 0.0821, None),
    (1.8847, 0.1931, 1.6935),
    (-0.9666, 0.0408, 1.80518),  # 10
    (1.7802, 0.0584, None),
    (-1.5388, 0.0898, 1.6779),
    (-0.6182, 0.0041, None),
    (-37.9867, 0.0825, 1.6779),
    (-1.1989, 1.550357, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3994574A/embodiment-3")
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
