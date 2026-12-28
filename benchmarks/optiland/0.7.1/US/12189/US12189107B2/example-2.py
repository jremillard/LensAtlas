"""US12189107B2/example-2: microscope scan lens, 10 elements, 60 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 7.50012

ROWS = [  # radius, thickness, index
    (INF, 53.55, None),  # 1
    (-23.8529, 12.0, 1.5168),
    (-77.8908, 8.0, 1.49782),
    (-36.0676, 3.5, None),
    (141.3954, 9.5, 1.49782),  # 5
    (-65.6628, 2.0, None),
    (117.4037, 10.5, 1.456),
    (-56.5472, 2.5, 1.720467),
    (INF, 0.2, None),
    (53.4466, 8.0, 1.59319),  # 10
    (2062.1589, 0.2, None),
    (47.5676, 6.5, 1.808095),
    (213.568, 2.5, 1.738),
    (25.4452, 2.5, None),
    (28.1569, 12.0, 1.456),  # 15
    (-51.3695, 2.5, 1.64),
    (32.6237, 30.313, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12189107B2/example-2")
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
