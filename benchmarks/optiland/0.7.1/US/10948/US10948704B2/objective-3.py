"""US10948704B2/objective-3: microscope objective, 13 elements, 4.5 mm, NA 0.945. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d0, d1, d5, d8
    1: (8.505, 0.17, 0.411, 0.766, 0.742),
    2: (8.505, 0.11, 0.441, 1.178, 0.33),
    3: (8.505, 0.23, 0.382, 0.33, 1.178),
}


def rows(d0, d1, d5, d8):
    """Radius, thickness, index."""
    return [
        (7.2219, 2.219, 1.7434),  # 1
        (12.8369, 0.873, None),
        (9.3597, 1.541, 1.51825),
        (4.5391, 3.857, None),
        (-7.744, 1.0, 1.88815),  # 5
        (6.1667, 4.787, 1.49846),
        (-13.9497, 0.3, None),
        (32.513, 4.219, 1.43986),
        (-6.6859, 1.55, 1.48915),
        (10.3782, 6.847, 1.43986),  # 10
        (-11.6236, 0.3, None),
        (10.4578, 6.788, 1.43986),
        (-15.0477, 1.5, 1.61664),
        (-71.1197, d8, None),
        (14.198, 3.875, 1.43986),  # 15
        (-12.7782, 1.2, 1.64132),
        (45.764, d5, None),
        (5.5255, 2.241, 1.57098),
        (7.2937, 0.2, None),
        (3.3487, 3.681, 1.77621),  # 20
        (3.0339, d1, None),
        (INF, d0, 1.52626),
        (INF, 0.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10948704B2/objective-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (epd, *spaces) in POSITIONS.items():
    if position == 1:  # the only setting with a printed focal length
        out[f"f_{position}"] = value(build(rows(*spaces), epd).paraxial.f2())
print(json.dumps(out))
