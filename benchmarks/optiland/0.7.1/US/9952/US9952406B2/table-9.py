"""US9952406B2/table-9: camera lens, 7 elements, 4.4 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.4 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.931, 0.367, (1.544, 56.1)),  # 1: stop
    (2.993, 0.103, None),
    (2.75, 0.411, (1.544, 56.1)),
    (-11.262, 0.1, None),
    (-13.547, 0.24, (1.639, 23.2)),  # 5
    (4.743, 0.219, None),
    (3.212, 0.285, (1.544, 56.1)),
    (4.233, 0.33, None),
    (-6.818, 0.371, (1.544, 56.1)),
    (-2.855, 0.138, None),  # 10
    (-2.675, 0.428, (1.639, 23.2)),
    (-2.329, 0.323, None),
    (14.684, 0.674, (1.534, 55.7)),
    (1.55, 0.213, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.61, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9952406B2/table-9")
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
# From surface 14, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[13:-1])
print(json.dumps(out))
