"""US8054562B2/example-12: camera lens, 6 elements, 5.7 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 5.7 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.11, 2.0, (1.7725, 49.6)),  # 1
    (3.03, 1.15, None),
    (10.98, 2.5, (1.883, 40.8)),
    (-17.03, 0.95, None),
    (-13.49, 1.2, (1.8467, 23.8)),  # 5
    (11.16, 0.45, None),
    (INF, 0.04, None),  # 7: stop
    (INF, 2.9, (1.755, 52.3)),
    (-5.37, 0.15, None),
    (8.87, 3.5, (1.755, 52.3)),  # 10
    (-8.87, 1.0, None),
    (-7.0, 0.8, (1.9229, 18.9)),
    (-73.6, 3.35, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 0.6, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8054562B2/example-12")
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
# From surface 13, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[12:-1])
print(json.dumps(out))
