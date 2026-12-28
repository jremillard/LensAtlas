"""US2382669A/example-1: camera lens, 6 elements, 100 mm, f/3.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 3.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (34.4, 4.7, (1.516, 64)),  # 1
    (-200, 2.0, (1.617, 36.6)),
    (82.2, 7.7, None),
    (23.5, 3.7, (1.516, 64)),
    (266.7, 1.6, (1.617, 36.6)),  # 5
    (43.8, 5.1, None),
    (INF, 23.0, None),  # 7: stop
    (-13.6, 2.0, (1.611, 57.2)),
    (-72.6, 4.0, (1.605, 38.2)),
    (-22.3, 32.7, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2382669A/example-1")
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
