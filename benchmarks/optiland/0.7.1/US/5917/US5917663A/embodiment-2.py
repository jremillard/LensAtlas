"""US5917663A/embodiment-2: camera lens, 8 elements, 28.61 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 28.61 / 2.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (60.5, 3.5, (1.67003, 47.07)),  # 1
    (118.3, 0.1, None),
    (36.9, 1.5, (1.5168, 64.1)),
    (15.4, 4.0, None),
    (28.2, 1.5, (1.5168, 64.1)),  # 5
    (15.13, 14.4, None),
    (28.6, 4.4, (1.66755, 41.96)),
    (INF, 1.35, None),
    (INF, 4.0, (1.62041, 60.14)),
    (-33.97, 1.0, None),  # 10
    (INF, 4.3, None),  # 11: stop
    (-20.8, 2.55, (1.7552, 27.61)),
    (53.18, 1.0, None),
    (-46.001, 3.1, (1.67025, 57.53)),
    (-17.9, 0.1, None),  # 15
    (109.097, 3.5, (1.67025, 57.53)),
    (-34.8, 38.9793, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5917663A/embodiment-2")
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
