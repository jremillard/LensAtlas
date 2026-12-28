"""US7982961B2/table-3: microscope objective, 12 elements, 9 mm, NA 0.8. Optiland 0.7.1.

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
    (11.0024, 2.7963, 1.74),  # 1
    (15.7407, 1.5001, 1.48749),
    (8.0524, 6.0834, None),
    (-10.9067, 2.6575, 1.6134),
    (-80.3661, 4.8881, 1.497),  # 5
    (-26.1348, 0.5, None),
    (133.8761, 6.3553, 1.43875),
    (-10.937, 1.5, 1.63775),
    (-21.3045, 1.0, None),
    (21.5593, 5.4413, 1.43875),  # 10
    (-26.1015, 1.5, 1.63775),
    (15.6541, 6.489, 1.497),
    (-30.2237, 0.3, None),
    (16.1325, 3.1199, 1.497),
    (77.3158, 0.3, None),  # 15
    (9.2588, 3.6699, 1.56907),
    (15.9503, 0.2, None),
    (11.1623, 7.4753, 1.883),
    (6.1356, 1.4134, None),
    (INF, 0.17, 1.521),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7982961B2/table-3")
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
