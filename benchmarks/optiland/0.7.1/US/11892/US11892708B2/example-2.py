"""US11892708B2/example-2: wide-angle lens, 10 elements, 5.13 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 5.13 / 2.91

ROWS = [  # radius, thickness, (index, Abbe number)
    (37.835, 1.9, (1.8515, 40.8)),  # 1
    (11.044, 5.89, None),
    (16.936, 1.05, (2.001, 29.1)),
    (10.396, 7.26, None),
    (-14.348, 0.85, (1.8515, 40.8)),  # 5
    (78.512, 1.83, None),
    (-171.522, 3.9, (1.9165, 31.6)),
    (-16.12, 6.99, None),
    (INF, 13.4, (1.51633, 64.1)),
    (INF, 2.05, None),  # 10
    (INF, 1.65, None),  # 11: stop
    (32.437, 0.5, (1.90043, 37.4)),
    (11.736, 3.0, (1.54072, 47.2)),
    (-19.189, 0.15, None),
    (INF, 13.4, (1.51633, 64.1)),  # 15
    (INF, 2.17, None),
    (40.449, 2.0, (1.80809, 22.8)),
    (-112.028, 0.15, None),
    (19.706, 4.25, (1.497, 81.6)),
    (-26.991, 0.32, None),  # 20
    (-125.299, 0.75, (2.00069, 25.5)),
    (9.886, 6.9, (1.497, 81.6)),
    (-22.112, 13.21, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11892708B2/example-2")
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
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
