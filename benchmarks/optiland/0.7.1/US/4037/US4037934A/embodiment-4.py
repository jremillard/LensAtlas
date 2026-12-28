"""US4037934A/embodiment-4: microscope objective, 8 elements, 1 mm, NA 0.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.9

ROWS = [  # radius, thickness, index
    (-45.024, 0.263, 1.487),  # 1
    (3.255, 0.956, 1.434),
    (-1.143, 0.263, 1.618),
    (-9.768, 0.359, None),
    (3.59, 0.478, 1.618),  # 5
    (-8.052, 0.048, None),
    (1.553, 0.837, 1.487),
    (-2.17, 0.239, 1.689),
    (7.246, 0.179, None),
    (1.113, 0.394, 1.434),  # 10
    (4.929, 0.019, None),
    (0.704, 0.598, 1.774),
    (0.911, 0.129, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4037934A/embodiment-4")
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
