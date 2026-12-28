"""US3740120A/table-3: camera lens, 8 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 9
EPD = 1 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number) at the e line
    (1.1168, 0.0938, (1.48914, 70.22)),  # 1
    (0.6502, 0.232, None),
    (2.5134, 0.1063, (1.67133, 41.64)),
    (-5.1781, 0.0036, None),
    (2.6916, 0.0659, (1.48914, 70.22)),  # 5
    (0.4386, 0.333, None),
    (0.8065, 0.2499, (1.67341, 46.82)),
    (1.3128, 0.07475, None),
    (INF, 0.03265, None),  # 9: stop
    (2.1461, 0.1343, (1.69401, 54.48)),  # 10
    (-1.6137, 0.1053, None),
    (-1.1436, 0.0394, (1.7918, 25.87)),
    (1.6062, 0.0573, None),
    (-1.4697, 0.0788, (1.69401, 54.48)),
    (-0.7285, 0.0036, None),  # 15
    (4.1926, 0.1071, (1.69401, 54.48)),
    (-0.9818, 1.373, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3740120A/table-3")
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
