"""US11029488B2/table-9: telephoto lens, 23 elements, 339.55 mm, f/5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 339.55 / 5.77

ROWS = [  # radius, thickness, (index, Abbe number)
    (437.9481, 4.34, (1.48749, 70.24)),  # 1
    (-437.9481, 0.23, None),
    (88.2356, 9.23, (1.497, 81.54)),
    (-318.68, 1.95, (1.6516, 58.62)),
    (184.2906, 1.05, None),  # 5
    (52.2197, 2.06, (1.51742, 52.43)),
    (35.07, 10.6, (1.497, 81.54)),
    (99.3624, 10.11, None),
    (58.2609, 4.38, (1.90366, 31.31)),
    (128.22, 1.95, (1.8061, 40.93)),  # 10
    (34.8158, 16.62, None),
    (41.4281, 2.32, (1.56732, 42.82)),
    (29.503, 7.11, (1.43875, 94.66)),
    (439.0296, 8.52, None),
    (INF, 3.71, None),  # 15: stop
    (356.6297, 1.03, (1.8515, 40.78)),
    (50.9986, 2.89, None),
    (-79.33, 0.9, (1.72916, 54.09)),
    (34.971, 3.28, (1.84666, 23.78)),
    (109.9049, 6.41, None),  # 20
    (130.59, 2.63, (1.89286, 20.36)),
    (45.984, 7.61, (1.67003, 47.2)),
    (-108.5346, 20.15, None),
    (129.0771, 5.69, (1.60342, 38.03)),
    (-82.4767, 16.42, None),  # 25
    (-104.7176, 1.75, (1.72916, 54.68)),
    (-1000.2365, 16.4673, None),
    (32790.3739, 1.7, (1.59282, 68.62)),
    (66.582, 7.31, (1.58144, 40.75)),
    (-84.7954, 7.2101, None),  # 30
    (-96.5684, 1.7, (1.883, 39.22)),
    (57.5699, 10.6486, (1.5927, 35.31)),
    (-40.0355, 1.7, (1.8707, 40.73)),
    (336.5662, 0.2, None),
    (68.9256, 7.01, (1.51823, 58.9)),  # 35
    (-506.842, 1.7, (2.001, 29.13)),
    (-754.5895, 38.2207, None),
    (INF, 3.2, (1.5168, 64.2)),
    (INF, 0.000714, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11029488B2/table-9")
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
# From surface 37, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[36:-1])
)
print(json.dumps(out))
