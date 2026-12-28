"""US6501603B2/embodiment-3: microscope objective, 17 elements, 9.006 mm, NA 0.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 16.9313

ROWS = [  # radius, thickness, index
    (12.3982, 5.15, 1.61293),  # 1
    (-95.8203, 1.75, 1.51633),
    (8.4093, 5.65, None),
    (-8.8733, 1.65, 1.52944),
    (25.6275, 7.05, 1.43875),  # 5
    (-10.9414, 0.12, None),
    (11.8757, 3.3649, 1.497),
    (26.305, 0.25, None),
    (11.5665, 6.3698, 1.43875),
    (-18.1665, 1.5, 1.6134),  # 10
    (6.9886, 6.1162, None),
    (-6.2707, 1.5024, 1.59551),
    (-26.5356, 4.7695, 1.43875),
    (-10.8233, 0.2, None),
    (-30.1344, 4.8264, 1.43875),  # 15
    (-12.1419, 0.12, None),
    (25.4913, 6.5, 1.43875),
    (-17.0397, 1.95, 1.755),
    (-223.7456, 0.12, None),
    (25.3665, 1.95, 1.52944),  # 20
    (11.9889, 6.48, 1.497),
    (-56.1096, 0.12, None),
    (10.9323, 3.15, 1.497),
    (25.5003, 0.2, None),
    (6.5059, 5.7597, 1.755),  # 25
    (2.406, 1.61, 1.45853),
    (INF, 2.04, 1.333),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US6501603B2/embodiment-3")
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
