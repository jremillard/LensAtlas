"""US12585098B2/embodiment-2: microscope objective, 12 elements, 190 mm, NA 0.025. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 9.5

ROWS = [  # radius, thickness, index
    (15.579, 2.175, 1.497),  # 1
    (-255.11, 0.25, None),
    (34.675, 1.788, 1.497),
    (-37.361, 0.801, None),
    (-31.214, 1.0, 1.816),  # 5
    (40.589, 1.868, None),
    (INF, 14.943, None),
    (-41.147, 1.0, 1.816),
    (18.33, 0.529, None),
    (20.663, 2.43, 1.6201),  # 10
    (-9.202, 0.54, None),
    (-8.51, 1.0, 1.816),
    (-20.929, 24.793, None),
    (19.82, 1.0, 1.816),
    (12.108, 7.735, None),  # 15
    (-16.461, 1.0, 1.816),
    (147.48, 2.548, None),
    (27.444, 2.509, 1.4378),
    (111.858, 0.25, None),
    (77.849, 1.0, 1.816),  # 20
    (31.795, 1.619, None),
    (76.185, 7.139, 1.5046),
    (-16.93, 0.25, None),
    (-400.0, 2.871, 1.6201),
    (-42.15, 21.0, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12585098B2/embodiment-2")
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
