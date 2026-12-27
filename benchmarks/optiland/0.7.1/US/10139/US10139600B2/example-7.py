"""US10139600B2/example-7: camera lens, 14 elements, 109.87 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 109.87 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (98.6329, 4.0685, (1.95375, 32.32)),  # 1
    (265.6927, 0.1, None),
    (84.9775, 5.9801, (1.497, 81.61)),
    (-867.6957, 0.5145, None),
    (INF, 1.85, (1.51742, 52.43)),  # 5
    (68.1251, 4.5996, (1.883, 39.22)),
    (182.1538, 1.5902, None),
    (INF, 1.7714, (1.6398, 34.49)),
    (34.1208, 9.6667, (1.55032, 75.5)),
    (INF, 8.1424, None),  # 10
    (INF, 4.4073, None),  # 11: stop
    (2866.8705, 3.598, (1.84913, 22.54)),
    (-65.5911, 1.5184, (1.883, 39.22)),
    (53.9698, 19.9236, None),
    (-270.5866, 3.9948, (1.59319, 67.9)),  # 15
    (-53.9096, 1.6333, (1.68893, 31.16)),
    (-102.2223, 0.1, None),
    (49.5222, 10.4064, (1.59319, 67.9)),
    (-79.5798, 1.8404, (1.76182, 26.61)),
    (79.5798, 10.9962, None),  # 20
    (115.6491, 6.9901, (2.001, 29.13)),
    (-96.9807, 16.9467, None),
    (-42.5912, 2.3004, (1.5168, 64.2)),
    (442.752, 21.1551, None),
    (INF, 3.2, (1.5168, 64.2)),  # 25
    (INF, 1.0297, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10139600B2/example-7")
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
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[23:-1])
)
print(json.dumps(out))
