"""US12791833B2/example-1: camera lens, 11 elements, 6.27 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 6.27 / 5.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.8495, 0.9998, (1.84666, 23.78)),  # 1
    (4.6897, 1.0832, None),
    (11.2206, 0.9998, (1.83481, 42.74)),
    (5.4071, 1.1273, None),
    (-36.554, 1.0098, (1.497, 81.54)),  # 5
    (5.424, 2.9602, (1.8919, 37.13)),
    (-15.3513, 0.0998, None),
    (26.2012, 0.9998, (1.8044, 39.58)),
    (3.7356, 0.3369, None),
    (7.6924, 1.8038, (1.89286, 20.36)),  # 10
    (INF, 1.2935, None),
    (INF, 0.0998, None),  # 12: stop
    (16.6504, 2.2359, (1.7725, 49.6)),
    (-5.6626, 1.055, None),
    (-14.457, 0.9999, (1.89286, 20.36)),  # 15
    (7.1738, 0.2369, None),
    (16.3518, 4.4954, (1.497, 81.54)),
    (-3.9283, 0.7498, (1.89286, 20.36)),
    (-5.8624, 2.2519, None),
    (20.6611, 2.2314, (1.95906, 17.47)),  # 20
    (-63.2423, 1.0, None),
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 4.8742, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12791833B2/example-1")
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
