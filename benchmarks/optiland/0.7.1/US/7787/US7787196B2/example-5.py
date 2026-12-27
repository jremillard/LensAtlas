"""US7787196B2/example-5: camera lens, 6 elements, 12 mm, f/2. Optiland 0.7.1.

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
    (11.03, 2.85, (1.8348, 42.7)),  # 1
    (66.25, 0.99, None),
    (INF, 1.0, None),  # 3: stop
    (-7.5, 0.6, (1.7174, 29.5)),
    (4.46, 3.63, (1.8348, 42.7)),  # 5
    (-8.99, 0.15, None),
    (17.59, 1.7, (1.8348, 42.7)),
    (INF, 1.46, None),
    (-4.64, 0.91, (1.6129, 37)),
    (14.03, 2.66, (1.7725, 49.6)),  # 10
    (-10.98, 2.32, None),
    (INF, 0.9, (1.5231, 54.5)),
    (INF, 1.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7787196B2/example-5")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
