"""US4189212A/example-8: zoom lens, 11 elements, 25.5 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 25.5 / 4

ROWS = [  # radius, thickness, (index, Abbe number)
    (80, 3.5, (1.77279, 49.4)),  # 1
    (32.471, 10.0, None),
    (-630, 5.0, (1.60342, 38)),
    (-70.3, 0.1, None),
    (-217.401, 3.3, (1.80279, 46.8)),  # 5
    (38.907, 18.9, None),
    (57.924, 3.6, (1.80518, 25.5)),
    (106.702, 35.412, None),
    (56.8, 2.9, (1.53172, 48.9)),
    (-86.7, 1.2, (1.80518, 25.5)),  # 10
    (-219.5, 0.1, None),
    (31.648, 4.0, (1.50137, 56.5)),
    (201, 0.1, None),
    (21.636, 6.8, (1.50137, 56.5)),
    (72.7, 1.0, None),  # 15
    (INF, 2.8, None),  # 16: stop
    (-2100, 2.4, (1.79504, 28.4)),
    (16.739, 1.9, None),
    (185, 3.8, (1.4645, 65.8)),
    (-57.432, 0.1, None),  # 20
    (174.5, 2.3, (1.50137, 56.5)),
    (-58.829, 39.612, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4189212A/example-8")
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
