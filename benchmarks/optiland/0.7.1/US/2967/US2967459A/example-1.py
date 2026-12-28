"""US2967459A/example-1: camera lens, 6 elements, 1 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1 / 3.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.28417, 0.08596, (1.6935, 53.4)),  # 1
    (INF, 0.02686, (1.62374, 47)),
    (0.20166, 0.02177, None),
    (0.40762, 0.05174, (1.54869, 45.4)),
    (0.81033, 0.0324, None),  # 5
    (INF, 0.03999, None),  # 6: stop
    (-0.55519, 0.03506, (1.52944, 51.8)),
    (-0.26899, 0.01357, None),
    (-0.20426, 0.02375, (1.64769, 33.9)),
    (INF, 0.12045, (1.717, 47.9)),  # 10
    (-0.28363, 0.8649, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2967459A/example-1")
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
