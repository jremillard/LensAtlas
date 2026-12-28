"""US5739958A/embodiment-5: microscope objective, 12 elements, 3 mm, NA 0.7. Optiland 0.7.1.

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
    (23.7958, 2.5, 1.84666),  # 1
    (-4.2614, 0.9, 1.74),
    (8.4468, 3.0, None),
    (-3.0488, 5.9355, 1.52944),
    (11.1787, 7.0168, 1.497),  # 5
    (-8.35, 0.2, None),
    (28.4429, 1.1, 1.883),
    (9.8799, 3.5, 1.43875),
    (-29.5303, 1.626, None),
    (11.8392, 4.5, 1.43875),  # 10
    (-16.4265, 1.0, 1.6134),
    (16.8675, 2.5, 1.43875),
    (-89.6205, 1.9951, None),
    (11.4323, 4.0, 1.43875),
    (-12.5729, 1.25, 1.6445),  # 15
    (-24.5759, 0.2, None),
    (5.7706, 2.0003, 1.883),
    (10.6324, 3.95, None),
    (INF, 1.2, 1.52289),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5739958A/embodiment-5")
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
