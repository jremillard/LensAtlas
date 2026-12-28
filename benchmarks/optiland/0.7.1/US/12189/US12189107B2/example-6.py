"""US12189107B2/example-6: microscope scan lens, 10 elements, 60 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 7.50004

ROWS = [  # radius, thickness, index
    (INF, 52.7, None),  # 1
    (-23.3121, 8.0, 1.458504),
    (-83.9105, 7.0, 1.49782),
    (-38.1125, 8.0, None),
    (-416.3051, 9.0, 1.456),  # 5
    (-45.3519, 0.5, None),
    (161.0017, 11.0, 1.456),
    (-49.1879, 2.5, 1.720467),
    (-147.7998, 0.5, None),
    (48.8897, 8.5, 1.59319),  # 10
    (459.9026, 0.5, None),
    (48.2794, 6.5, 1.808095),
    (153.1202, 2.5, 1.738),
    (24.6361, 2.5, None),
    (24.89, 12.5, 1.456),  # 15
    (-61.8989, 2.5, 1.64),
    (28.8701, 30.2538, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12189107B2/example-6")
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
