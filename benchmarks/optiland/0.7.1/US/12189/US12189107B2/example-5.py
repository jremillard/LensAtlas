"""US12189107B2/example-5: microscope scan lens, 11 elements, 60 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 7.50009

ROWS = [  # radius, thickness, index
    (INF, 53.1, None),  # 1
    (-23.379, 5.0, 1.5168),
    (-521.0717, 9.0, 1.456),
    (-36.5677, 9.0, None),
    (-186.5659, 6.5, 1.49782),  # 5
    (-55.9777, 0.2, None),
    (323.4123, 8.0, 1.49782),
    (-70.7578, 0.2, None),
    (75.9315, 9.5, 1.456),
    (-109.1223, 2.5, 1.720467),  # 10
    (747.788, 0.2, None),
    (46.4635, 6.5, 1.49782),
    (136.4644, 0.2, None),
    (60.2797, 3.0, 1.738),
    (22.4138, 6.0, 1.808095),  # 15
    (28.1885, 2.5, None),
    (29.5269, 11.0, 1.456),
    (-60.8791, 2.5, 1.6516),
    (31.8482, 30.3736, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12189107B2/example-5")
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
