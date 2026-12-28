"""US6501603B2/embodiment-1: microscope objective, 15 elements, 9 mm, NA 0.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius, thickness, index
    (12.9456, 4.3, 1.59551),  # 1
    (275.8289, 4.2061, 1.58313),
    (9.5247, 7.7007, None),
    (-8.0217, 1.3, 1.5213),
    (15.1795, 5.293, 1.497),  # 5
    (-10.0545, 0.15, None),
    (33.7967, 4.0077, 1.56907),
    (117.7917, 0.2, None),
    (15.2713, 5.6154, 1.497),
    (-10.5297, 1.25, 1.52944),  # 10
    (11.5515, 6.4169, None),
    (-6.3567, 1.38, 1.52944),
    (46.1798, 5.15, 1.497),
    (-12.4106, 0.2, None),
    (65.8633, 4.2443, 1.56907),  # 15
    (-16.6372, 0.2, None),
    (16.7495, 5.15, 1.43875),
    (-16.0509, 1.4, 1.755),
    (11.8551, 4.65, 1.43875),
    (-14.8325, 0.15, None),  # 20
    (6.7964, 3.5, 1.56907),
    (8.2501, 0.2, None),
    (5.4698, 4.8257, 1.755),
    (4.8742, 1.4, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US6501603B2/embodiment-1")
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
