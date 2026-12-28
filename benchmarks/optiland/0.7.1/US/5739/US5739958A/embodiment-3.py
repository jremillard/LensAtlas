"""US5739958A/embodiment-3: microscope objective, 12 elements, 3 mm, NA 0.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.2

ROWS = [  # radius, thickness, index
    (22.7825, 2.5, 1.84666),  # 1
    (-6.2752, 0.9, 1.74),
    (10.8858, 8.7675, None),
    (-3.1662, 3.6439, 1.6134),
    (55.2564, 5.3839, 1.497),  # 5
    (-6.6151, 0.2, None),
    (48.3711, 1.1, 1.883),
    (8.8222, 3.5, 1.43875),
    (-16.7912, 1.1987, None),
    (11.3298, 3.8, 1.43875),  # 10
    (-22.3672, 1.0, 1.52944),
    (11.8605, 3.0, 1.43875),
    (-88.7979, 1.4499, None),
    (10.4821, 4.0, 1.43875),
    (-10.0046, 1.25, 1.6445),  # 15
    (-19.2358, 0.2, None),
    (5.5914, 2.0003, 1.883),
    (11.0439, 3.28, None),
    (INF, 1.2, 1.52289),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5739958A/embodiment-3")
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
