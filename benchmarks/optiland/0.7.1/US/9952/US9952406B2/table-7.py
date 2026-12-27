"""US9952406B2/table-7: camera lens, 7 elements, 4.294 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.294 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.957, 0.369, (1.544, 56.1)),  # 1: stop
    (3.273, 0.1, None),
    (2.922, 0.395, (1.544, 56.1)),
    (-9.89, 0.1, None),
    (-11.571, 0.24, (1.639, 23.2)),  # 5
    (4.736, 0.204, None),
    (3.225, 0.301, (1.544, 56.1)),
    (4.458, 0.292, None),
    (-6.636, 0.388, (1.544, 56.1)),
    (-2.827, 0.091, None),  # 10
    (-2.549, 0.402, (1.639, 23.2)),
    (-2.415, 0.255, None),
    (7.668, 0.824, (1.534, 55.7)),
    (1.542, 0.238, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.609, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9952406B2/table-7")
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
