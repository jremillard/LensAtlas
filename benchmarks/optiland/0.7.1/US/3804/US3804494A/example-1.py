"""US3804494A/example-1: telephoto lens, 6 elements, 100 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 100 / 5

ROWS = [  # radius, thickness, (index, Abbe number)
    (27.37, 3.0, (1.4875, 70.2)),  # 1
    (87.09, 1.5, None),
    (24.47, 1.5, (1.7283, 28.5)),
    (15.93, 3.0, (1.5014, 56.4)),
    (76.67, 10.0, None),  # 5
    (INF, 1.5, (1.744, 44.8)),
    (59.87, 9.315, None),
    (INF, 15.685, None),  # 8: stop
    (-12.05, 1.0, (1.713, 54)),
    (-83.24, 0.5, None),  # 10
    (355.59, 2.5, (1.5927, 35.5)),
    (-18.27, 25.5, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3804494A/example-1")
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
