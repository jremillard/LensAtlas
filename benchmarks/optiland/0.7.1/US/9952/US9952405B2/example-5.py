"""US9952405B2/example-5: camera lens, 10 elements, 66.37 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 66.37 / 2.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (27.9275, 4.55, (1.83481, 42.72)),  # 1
    (67.282, 0.21, None),
    (23.2448, 4.66, (1.51633, 64.14)),
    (122.346, 0.0385, None),
    (109.3991, 0.84, (1.64109, 34.21)),  # 5
    (15.9165, 8.82, None),
    (INF, 9.7, None),  # 7: stop
    (-18.6461, 2.94, (1.64279, 64.42)),
    (-12.7467, 1.27, (1.5927, 35.31)),
    (-66.6677, 0.21, None),  # 10
    (-54.4539, 3.36, (1.92119, 23.96)),
    (-35.1373, 0.42, None),
    (-201.7645, 4.04, (1.7432, 49.34)),
    (-39.9237, 1.69, None),
    (275.284, 3.79, (1.71322, 61.14)),  # 15
    (-93.3333, 2.54, (1.64007, 34.28)),
    (119.9969, 3.36, None),
    (209.9983, 2.95, (1.85001, 43)),
    (-364.216, 33.0, None),
    (INF, 3.0, (1.5168, 64.2)),  # 20
    (INF, 0.817, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9952405B2/example-5")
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[18:-1])
)
print(json.dumps(out))
