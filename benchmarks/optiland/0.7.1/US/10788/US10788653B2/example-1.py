"""US10788653B2/example-1: camera lens, 11 elements, 36.013 mm, f/2.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 36.013 / 2.72

ROWS = [  # radius, thickness, (index, Abbe number)
    (57.89274, 3.435, (1.51999, 64.23)),  # 1
    (-91.36596, 0.2, None),
    (19.964, 2.476, (1.79585, 25.21)),
    (31.99641, 1.01, (1.51999, 64.23)),
    (11.53491, 7.781, None),  # 5
    (INF, 5.177, None),  # 6: stop
    (-11.2727, 3.731, (1.73379, 31.54)),
    (151.21396, 6.01, (1.53775, 74.7)),
    (-17.96795, 0.2, None),
    (-91.95969, 3.453, (1.59522, 67.73)),  # 10
    (-20.4859, 0.2, None),
    (79.82503, 2.601, (1.71152, 55.92)),
    (-85.68681, 0.2, None),
    (28.17225, 2.632, (1.68207, 57.4)),
    (86.89963, 3.083, None),  # 15
    (109.40601, 1.0, (1.84999, 28.91)),
    (15.10055, 4.914, None),
    (77.82159, 6.0, (1.85001, 22.5)),
    (-84.59731, 8.155, None),
    (-23.53324, 6.0, (1.68437, 38.46)),  # 20
    (-18.19205, 10.0, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 6.105, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10788653B2/example-1")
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
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[20:-1])
)
print(json.dumps(out))
