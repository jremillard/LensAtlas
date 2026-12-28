"""US3108152A/table-2: telephoto lens, 5 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 8
EPD = 1 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number) at the e line
    (0.62637, 0.05, (1.62303, 60.1)),  # 1
    (1.0841, 0.0006, None),
    (0.45154, 0.042, (1.62303, 60.1)),
    (0.67283, 0.0006, None),
    (0.30417, 0.07378, (1.55897, 58.3)),  # 5
    (INF, 0.1312, (1.67764, 32)),
    (0.19572, 0.04248, None),
    (INF, 0.12452, None),  # 8: stop
    (0.51413, 0.028, (1.69416, 30.9)),
    (1.41901, 0.4812, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3108152A/table-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterialE(*glass) if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
