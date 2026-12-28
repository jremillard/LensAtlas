"""US4266860A/embodiment-2: camera lens, 10 elements, 36 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 36 / 3.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (61.849, 8.2, (1.60323, 42.5)),  # 1
    (-1037.164, 0.7, None),
    (1000, 1.5, (1.6779, 55.5)),
    (23.9, 6.8, None),
    (178.734, 1.5, (1.713, 53.9)),  # 5
    (42.672, 5.7, None),
    (34.11, 3.9, (1.59507, 35.6)),
    (81.925, 33.45, None),
    (72.84, 3.5, (1.62041, 60.3)),
    (-72.84, 1.0, (1.80518, 25.5)),  # 10
    (-144.173, 0.1, None),
    (INF, 0.1, None),  # 12: stop
    (26.644, 4.9, (1.51118, 50.9)),
    (246, 0.1, None),
    (20.743, 4.5, (1.5168, 64.2)),  # 15
    (27.99, 3.9, None),
    (-370.855, 1.5, (1.80518, 25.5)),
    (18.7, 5.2, None),
    (64.66, 3.8, (1.64831, 33.8)),
    (-39.168, 43.7, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4266860A/embodiment-2")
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
