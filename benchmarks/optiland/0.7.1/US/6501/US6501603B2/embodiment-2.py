"""US6501603B2/embodiment-2: microscope objective, 17 elements, 9 mm, NA 0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 16.2

ROWS = [  # radius, thickness, index
    (11.9255, 4.1005, 1.62004),  # 1
    (45.357, 3.0344, 1.51633),
    (8.0054, 5.3, None),
    (-8.8947, 1.5, 1.52944),
    (27.3967, 5.65, 1.43875),  # 5
    (-10.4156, 0.15, None),
    (13.3368, 3.4676, 1.497),
    (20.995, 0.2, None),
    (9.7286, 6.65, 1.43875),
    (-14.6373, 1.45, 1.52944),  # 10
    (6.245, 5.8619, None),
    (-6.2181, 1.5, 1.6134),
    (151.8782, 5.6132, 1.43875),
    (-11.647, 0.15, None),
    (-86.7269, 5.9843, 1.43875),  # 15
    (-12.701, 0.15, None),
    (20.1886, 7.5905, 1.43875),
    (-16.2153, 2.0, 1.755),
    (-128.2655, 0.5, None),
    (16.3873, 1.95, 1.52944),  # 20
    (10.4587, 6.0, 1.497),
    (-73.1879, 0.15, None),
    (8.0909, 3.0, 1.56907),
    (8.6328, 0.2, None),
    (5.6288, 3.7143, 1.755),  # 25
    (2.297, 1.61, 1.45853),
    (INF, 2.05, 1.333),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US6501603B2/embodiment-2")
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
