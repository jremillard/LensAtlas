"""US10139600B2/example-1: camera lens, 14 elements, 108.47 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 108.47 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (98.0201, 3.95, (1.95375, 32.32)),  # 1
    (265.8358, 0.1, None),
    (106.1474, 5.32, (1.55032, 75.5)),
    (-625.6445, 0.36, None),
    (INF, 1.73, (1.56732, 42.81)),  # 5
    (49.383, 5.98, (1.883, 39.22)),
    (192.1886, 1.49, None),
    (INF, 1.7, (1.6398, 34.49)),
    (30.778, 10.1, (1.55032, 75.5)),
    (INF, 6.01, None),  # 10
    (INF, 4.7, None),  # 11: stop
    (-380.4254, 3.07, (1.95906, 17.47)),
    (-70.629, 1.22, (1.8515, 40.78)),
    (51.2612, 18.19, None),
    (-230.3817, 5.18, (1.55032, 75.5)),  # 15
    (-39.23, 1.63, (1.68893, 31.16)),
    (-102.2608, 0.1, None),
    (48.4494, 8.75, (1.59282, 68.62)),
    (-82.654, 1.8, (1.76182, 26.61)),
    (82.654, 9.96, None),  # 20
    (119.8382, 7.04, (2.001, 29.13)),
    (-96.6341, 19.51, None),
    (-37.7586, 1.47, (1.5168, 64.21)),
    (-163.9992, 23.8566, None),
    (INF, 3.2, (1.5168, 64.2)),  # 25
    (INF, 1.0003, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10139600B2/example-1")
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
