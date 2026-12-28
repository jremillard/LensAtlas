"""US12613402B2/embodiment-3: microscope objective, 6 elements, 42.501 mm, NA 0.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 10.2002

ROWS = [  # radius, thickness, index
    (INF, 8.387, None),  # 1
    (28.577, 3.709, 1.6584),
    (-59.781, 1.745, None),
    (-14.931, 1.498, 1.5168),
    (14.904, 3.036, None),  # 5
    (-1355.818, 6.079, 1.497),
    (-10.859, 0.647, None),
    (85.315, 3.53, 1.497),
    (-22.999, 1.655, None),
    (-11.352, 1.499, 1.7433),  # 10
    (57.167, 3.054, None),
    (66.871, 5.137, 1.497),
    (-13.38, 45.207, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12613402B2/embodiment-3")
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
