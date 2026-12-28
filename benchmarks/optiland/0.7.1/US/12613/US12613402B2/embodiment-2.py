"""US12613402B2/embodiment-2: microscope objective, 6 elements, 42.248 mm, NA 0.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 10.9845

ROWS = [  # radius, thickness, index
    (INF, 1.942, None),  # 1
    (111.134, 6.933, 1.6584),
    (-23.684, 1.13, None),
    (-13.163, 2.596, 1.5168),
    (23.478, 1.6, None),  # 5
    (176.91, 9.596, 1.497),
    (-13.264, 0.5, None),
    (34.284, 7.507, 1.497),
    (-25.308, 1.642, None),
    (-15.462, 9.103, 1.7433),  # 10
    (14.871, 2.362, None),
    (22.161, 10.997, 1.497),
    (-14.687, 36.497, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12613402B2/embodiment-2")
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
