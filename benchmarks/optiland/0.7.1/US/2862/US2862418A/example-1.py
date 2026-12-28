"""US2862418A/example-1: telephoto lens, 8 elements, 1 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4  # the stop is behind it, no result depends on that
EPD = 1 / 3.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.2071, 0.1717, (1.72, 29.2)),  # 1
    (-6.2025, 0.0145, None),
    (INF, 0.1048, (1.5838, 46)),
    (0.4104, 0.9371, None),  # 4: stop
    (-2.1771, 0.0566, (1.7, 30.1)),  # 5
    (0.9303, 0.2053, (1.7, 47.8)),
    (-0.8306, 1.0399, None),
    (3.9984, 0.1234, (1.617, 55)),
    (-1.1306, 0.0747, (1.72, 29.2)),
    (-2.2932, 0.0073, None),  # 10
    (1.5435, 0.1234, (1.617, 55)),
    (-4.77, 0.0747, (1.72, 29.2)),
    (3.5972, 1.027, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2862418A/example-1")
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
