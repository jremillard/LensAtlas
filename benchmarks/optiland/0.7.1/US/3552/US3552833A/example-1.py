"""US3552833A/example-1: camera lens, 6 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 6
EPD = 1 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number) at the e line
    (0.6373, 0.06, (1.74795, 44.5)),  # 1
    (1.2995, 0.039, None),
    (0.2895, 0.1029, (1.69282, 49.5)),
    (1.1521, 0.0331, (1.67764, 32)),
    (0.1928, 0.09108, None),  # 5
    (INF, 0.13232, None),  # 6: stop
    (-0.202, 0.0359, (1.7407, 26.2)),
    (-0.2853, 0.0028, None),
    (-1.1428, 0.0432, (1.62287, 60.1)),
    (-0.4434, 0.0028, None),  # 10
    (-0.5971, 0.044, (1.61521, 58.4)),
    (-0.3237, 0.6838, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3552833A/example-1")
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
