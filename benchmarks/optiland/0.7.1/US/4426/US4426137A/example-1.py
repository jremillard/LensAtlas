"""US4426137A/example-1: camera lens, 6 elements, 100 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 100 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (65.58, 5.53, (1.7481, 52.06)),  # 1
    (165.4, 0.12, None),
    (37.47, 12.53, (1.67025, 57.58)),
    (463.86, 7.25, (1.62004, 36.35)),
    (23.59, 13.0, None),  # 5
    (INF, 12.799, None),  # 6: stop
    (-28.6, 1.84, (1.75692, 31.7)),
    (479.12, 7.62, (1.744, 45.06)),
    (-38.98, 9.828, None),
    (229.12, 5.53, (1.79668, 45.52)),  # 10
    (-82.33, 49.174, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4426137A/example-1")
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
