"""US3884556A/embodiment-3: camera lens, 7 elements, 1 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1 / 3.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.6253, 0.1858, (1.72, 42.1)),  # 1
    (3.2365, 0.0046, None),
    (0.9343, 0.0697, (1.618, 63.4)),
    (0.4107, 0.1802, None),
    (1.025, 0.0697, (1.713, 54)),  # 5
    (0.4124, 0.1263, None),
    (1.1107, 0.6153, (1.5955, 39.2)),
    (-0.7086, 0.01057, None),
    (INF, 0.06373, None),  # 9: stop
    (-1.1192, 0.2164, (1.8467, 23.9)),  # 10
    (3.8385, 0.0302, None),
    (-2.0152, 0.0929, (1.618, 63.4)),
    (-0.6649, 0.007, None),
    (-11.869, 0.1254, (1.618, 63.4)),
    (-0.9824, 1.7335, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3884556A/embodiment-3")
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
