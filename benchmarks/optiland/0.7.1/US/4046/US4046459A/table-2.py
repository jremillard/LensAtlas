"""US4046459A/table-2: camera lens, 7 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.3064, 0.0632, (1.61117, 55.9)),  # 1
    (0.6109, 0.3152, None),
    (3.7622, 0.0526, (1.60729, 49.3)),
    (0.7757, 0.21, None),
    (1.7619, 0.1053, (1.72342, 38)),  # 5
    (-9.1853, 0.15, None),
    (1.084, 0.3627, (1.60311, 60.7)),
    (-1.3336, 0.0745, None),
    (INF, 0.2165, None),  # 9: stop
    (-0.6365, 0.0351, (1.74077, 27.8)),  # 10
    (1.8877, 0.0491, None),
    (-2.563, 0.0947, (1.6935, 53.3)),
    (-0.6112, 0.007, None),
    (-26.827, 0.0912, (1.6935, 53.3)),
    (-1.1736, 1.2807, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4046459A/table-2")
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
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
