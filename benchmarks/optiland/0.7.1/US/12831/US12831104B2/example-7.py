"""US12831104B2/example-7: camera lens, 15 elements, 73.18 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 73.18 / 1.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (86.3436, 3.855, (1.9229, 18.9)),  # 1
    (240.9219, 0.1, None),
    (109.1989, 5.811, (1.7495, 35.28)),
    (-148.8703, 1.0, (1.9229, 20.88)),
    (100.0, 11.212, None),  # 5
    (40.0083, 1.0, (1.9037, 31.31)),
    (23.8536, 8.324, (1.6968, 55.53)),
    (541.8771, 3.546, None),
    (INF, 2.242, None),  # 9: stop
    (-102.6387, 2.695, (1.859, 22.73)),  # 10
    (-47.9027, 1.94, (1.553, 55.07)),
    (32.6973, 21.558, None),
    (34.278, 7.412, (1.7015, 41.24)),
    (-122.6095, 0.204, None),
    (-30343.067, 1.113, (1.9537, 32.32)),  # 15
    (31.2978, 6.189, (1.7639, 48.49)),
    (-1254.1635, 1.4, None),
    (141.835, 5.0, (1.5378, 74.7)),
    (-48.4566, 1.0, (1.6398, 34.47)),
    (90.6288, 2.112, None),  # 20
    (240.5167, 1.001, (1.8548, 24.8)),
    (37.9682, 0.1, None),
    (37.4387, 12.07, (2.0007, 25.46)),
    (-277.6337, 5.753, None),
    (-23.7721, 1.076, (1.673, 38.26)),  # 25
    (-96.5381, 9.0, None),
    (INF, 1.6, (1.5168, 63.88)),
    (INF, 1.007556, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12831104B2/example-7")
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
