"""US6747804B2/numerical-example-2: microscope objective, 16 elements, 1.8 mm, NA 1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 5.04

ROWS = [  # radius, thickness, index
    (5.6059, 2.7188, 1.73777),  # 1
    (7.6346, 3.4905, 1.6779),
    (2.5781, 2.4894, None),
    (-1.9303, 2.8474, 1.741),
    (29.6373, 3.8192, 1.43875),  # 5
    (-4.1449, 0.0998, None),
    (-23.5004, 0.7607, 1.51633),
    (6.3117, 5.2361, 1.43875),
    (-8.5944, 0.1, None),
    (140.3679, 1.212, 1.755),  # 10
    (24.5755, 4.092, 1.43875),
    (-6.7987, 1.312, 1.755),
    (-20.1201, 0.0996, None),
    (27.4359, 2.6776, 1.43875),
    (-37.3858, 0.1, None),  # 15
    (10.0738, 5.0349, 1.43875),
    (-20.105, 1.024, 1.741),
    (8.2962, 4.9598, 1.43875),
    (-11.9388, 0.1, None),
    (5.7417, 3.6613, 1.43875),  # 20
    (41.4271, 0.1, None),
    (2.4571, 2.805, 1.755),
    (1.566, 0.5, 1.51633),
    (INF, 0.15, 1.51548),
    (INF, 0.17, 1.521),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US6747804B2/numerical-example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """From the last surface before the image plane."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
