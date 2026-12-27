"""US7787196B2/example-2: camera lens, 6 elements, 12 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 12 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.01, 3.0, (1.8348, 42.7)),  # 1
    (52.27, 0.21, None),
    (INF, 0.54, None),  # 3: stop
    (-8.1, 0.85, (1.7174, 29.5)),
    (4.67, 4.06, (1.8348, 42.7)),  # 5
    (-9.65, 0.15, None),
    (14.5, 1.71, (1.8348, 42.7)),
    (106.69, 1.6, None),
    (-4.91, 0.65, (1.6129, 37)),
    (-78.58, 2.15, (1.62041, 60.3)),  # 10
    (-13.65, 3.88, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7787196B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
