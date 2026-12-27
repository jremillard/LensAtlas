"""US9201213B2/example-6: telephoto lens, 11 elements, 1 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 1 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.0642017, 0.02062, (1.58144, 40.75)),  # 1
    (0.5085165, 0.11492, None),
    (0.6317055, 0.08251, (1.8, 29.84)),
    (6.8173768, 0.00206, None),
    (0.3987793, 0.14564, (1.497, 81.54)),  # 5
    (16.8650236, 0.0553, None),
    (3.4764624, 0.01547, (1.6668, 33.05)),
    (0.2909902, 0.11119, None),
    (-0.6126875, 0.02062, (1.51742, 52.43)),
    (0.2954432, 0.13256, (1.43875, 94.93)),  # 10
    (-0.6557125, 0.02062, None),
    (INF, 0.14892, None),  # 12: stop
    (0.4392788, 0.05154, (1.497, 81.54)),
    (-2.9032951, 0.03284, None),
    (1.0384115, 0.10308, (1.58913, 61.14)),  # 15
    (-0.3716181, 0.01546, (1.71736, 29.52)),
    (0.3932337, 0.10308, None),
    (0.6966758, 0.10818, (1.80518, 25.42)),
    (-0.5527062, 0.10308, None),
    (-0.4087779, 0.01546, (1.51742, 52.43)),  # 20
    (2.0186147, 0.05154, None),
    (INF, 0.02371, (1.51632, 64)),
    (INF, 0.2277, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9201213B2/example-6")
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


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
