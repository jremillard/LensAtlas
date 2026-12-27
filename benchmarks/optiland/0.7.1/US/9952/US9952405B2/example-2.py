"""US9952405B2/example-2: camera lens, 10 elements, 65.46 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 65.46 / 2.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (31.8182, 3.58, (1.95375, 32.32)),  # 1
    (72.8369, 0.29, None),
    (24.3719, 4.49, (1.51633, 64.14)),
    (178.2414, 0.039, None),
    (147.5914, 1.53, (1.69895, 30.13)),  # 5
    (17.1429, 8.81, None),
    (INF, 9.29, None),  # 7: stop
    (-20.9076, 2.85, (1.59282, 68.62)),
    (-14.2322, 1.27, (1.5927, 35.31)),
    (-93.3345, 0.5, None),  # 10
    (-55.8489, 3.36, (2.001, 29.13)),
    (-35.3295, 0.42, None),
    (-959.4877, 4.21, (1.7432, 49.34)),
    (-38.52, 1.68, None),
    (INF, 4.2, (1.72916, 54.68)),  # 15
    (-71.1866, 2.53, (1.5927, 35.31)),
    (-167.994, 5.88, None),
    (-93.3352, 4.2, (1.6727, 32.1)),
    (-247.0457, 30.0, None),
    (INF, 3.0, (1.5168, 64.2)),  # 20
    (INF, 1.9221, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9952405B2/example-2")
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
