"""US9952406B2/table-1: camera lens, 7 elements, 4.547 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.547 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.95, 0.37, (1.544, 56.1)),  # 1: stop
    (2.711, 0.08, None),
    (2.478, 0.514, (1.544, 56.1)),
    (-7.494, 0.1, None),
    (-8.354, 0.24, (1.639, 23.2)),  # 5
    (4.731, 0.213, None),
    (4.292, 0.317, (1.639, 23.2)),
    (4.034, 0.121, None),
    (-35.733, 0.467, (1.544, 56.1)),
    (-3.222, 0.259, None),  # 10
    (-2.446, 0.352, (1.639, 23.2)),
    (-2.118, 0.401, None),
    (-9.809, 0.763, (1.534, 55.7)),
    (2.087, 0.154, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.6069, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9952406B2/table-1")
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
