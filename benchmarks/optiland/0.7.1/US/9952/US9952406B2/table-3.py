"""US9952406B2/table-3: camera lens, 7 elements, 4.574 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.574 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.95, 0.378, (1.544, 56.1)),  # 1: stop
    (3.284, 0.1, None),
    (2.921, 0.4, (1.544, 56.1)),
    (-8.375, 0.1, None),
    (-9.516, 0.22, (1.639, 23.2)),  # 5
    (4.647, 0.254, None),
    (4.611, 0.35, (1.639, 23.2)),
    (4.472, 0.141, None),
    (-38.36, 0.367, (1.544, 56.1)),
    (-3.349, 0.381, None),  # 10
    (-1.934, 0.311, (1.639, 23.2)),
    (-1.766, 0.272, None),
    (-13.212, 0.902, (1.534, 55.7)),
    (2.062, 0.176, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.605, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9952406B2/table-3")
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
