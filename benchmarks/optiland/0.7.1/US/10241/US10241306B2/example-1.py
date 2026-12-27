"""US10241306B2/example-1: telephoto lens, 19 elements, 391.988 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 391.988 / 4.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (156.832, 12.0, (1.48749, 70.23)),  # 1
    (975.891, 14.0, None),
    (76.441, 14.0, (1.43875, 94.66)),
    (225.601, 30.254, None),
    (137.293, 3.2, (1.804, 46.58)),  # 5
    (46.986, 14.5, (1.43875, 94.66)),
    (584.139, 0.819, None),
    (73.885, 11.5, (1.43875, 94.66)),
    (-193.29, 2.8, (1.6968, 55.53)),
    (131.732, 30.161, None),  # 10
    (170.2, 6.342, (1.69895, 30.13)),
    (-126.703, 1.772, (1.91082, 35.25)),
    (-2889.433, 3.0, None),
    (INF, 19.0, None),  # 14: stop
    (359.25, 2.1, (1.8081, 22.76)),  # 15
    (-120.79, 0.85, (1.7432, 49.34)),
    (33.468, 28.4, None),
    (32.651, 1.0, (1.92286, 20.88)),
    (25.167, 5.0, (1.48749, 70.23)),
    (-105.351, 3.6, None),  # 20
    (100.678, 3.0, (1.8081, 22.76)),
    (-47.455, 0.9, (1.734, 51.47)),
    (20.878, 4.279, None),
    (-33.846, 0.9, (1.713, 53.87)),
    (107.524, 3.267, None),  # 25
    (45.267, 6.7, (1.60342, 38.03)),
    (-32.937, 2.2, (1.92286, 20.88)),
    (-56.485, 0.2, None),
    (62.735, 7.5, (1.738, 32.26)),
    (-28.328, 2.3, (1.92286, 20.88)),  # 30
    (-84.12, 32.981381, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10241306B2/example-1")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
