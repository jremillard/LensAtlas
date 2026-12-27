"""US12791833B2/example-11: camera lens, 11 elements, 8.23 mm, f/5.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 8.23 / 5.61

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.4445, 1.2741, (1.95375, 32.32)),  # 1
    (5.4447, 1.4197, None),
    (17.9765, 1.0, (1.95375, 32.32)),
    (7.5935, 1.0201, None),
    (-76.7417, 1.0098, (1.59522, 67.73)),  # 5
    (6.1781, 3.5243, (1.8515, 40.78)),
    (-14.2078, 0.0999, None),
    (12.502, 1.0002, (1.497, 81.54)),
    (3.6118, 0.8849, None),
    (5.2994, 2.0074, (1.8515, 40.78)),  # 10
    (7.9428, 1.255, None),
    (INF, 0.4998, None),  # 12: stop
    (232.0857, 2.4626, (1.72916, 54.68)),
    (-7.0088, 0.4415, None),
    (25.762, 0.9998, (1.80809, 22.76)),  # 15
    (8.1509, 1.3376, None),
    (15.2772, 4.2508, (1.497, 81.54)),
    (-6.9194, 0.7498, (1.89286, 20.36)),
    (-13.0367, 2.4647, None),
    (58.1807, 2.4449, (1.89286, 20.36)),  # 20
    (-33.917, 0.0, None),
    (INF, 1.5, (1.51633, 64.14)),
    (INF, 6.1598, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12791833B2/example-11")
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
