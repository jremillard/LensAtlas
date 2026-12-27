"""US10274704B2/example-9: camera lens, 13 elements, 103.03 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 103.03 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (73.0761, 6.2864, (1.95375, 32.32)),  # 1
    (340.6133, 0.1522, None),
    (46.8672, 11.7949, (1.53775, 74.7)),
    (-747.4351, 1.3297, (1.71736, 29.52)),
    (37.0837, 3.0563, None),  # 5
    (58.6171, 4.1803, (1.59522, 67.73)),
    (181.3674, 4.9401, None),
    (-553.7538, 3.3817, (1.95906, 17.47)),
    (-89.4862, 1.378, (1.8044, 39.59)),
    (53.2208, 17.9196, None),  # 10
    (INF, 7.6001, None),  # 11: stop
    (71.9487, 6.46, (1.816, 46.62)),
    (-65.798, 1.9104, (1.74077, 27.79)),
    (32.9278, 8.2443, (1.59522, 67.73)),
    (230.5076, 8.5168, None),  # 15
    (362.2624, 2.3568, (1.673, 38.15)),
    (47.2777, 15.2004, (1.95, 29.37)),
    (-37.7872, 1.5681, (1.673, 38.15)),
    (-1146.2603, 8.74, None),
    (-42.1776, 1.5201, (1.76182, 26.52)),  # 20
    (-78.1562, 24.7753, None),
    (INF, 3.2, (1.5168, 64.2)),
    (INF, 1.0175, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10274704B2/example-9")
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
