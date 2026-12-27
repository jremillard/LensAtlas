"""US9612426B2/example-1: telephoto lens, 11 elements, 1 mm, f/1.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 1 / 1.94

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.494234, 0.0462, (1.5168, 64.2)),  # 1
    (INF, 0.0041, None),
    (0.364845, 0.118, (1.497, 81.54)),
    (2.282456, 0.0182, None),
    (0.351479, 0.0457, (1.5168, 64.2)),  # 5
    (0.478681, 0.0364, None),
    (2.081053, 0.0209, (1.6134, 44.27)),
    (0.223391, 0.0158, None),
    (0.263812, 0.0696, (1.618, 63.33)),
    (1.160473, 0.0201, (1.6134, 44.27)),  # 10
    (0.23915, 0.069, None),
    (INF, 0.1302, None),  # 12: stop
    (-0.259672, 0.0152, (1.84661, 23.78)),
    (-1.510917, 0.0506, (1.92286, 20.88)),
    (-0.397829, 0.0034, None),  # 15
    (1.328409, 0.0546, (1.48749, 70.23)),
    (-0.394975, 0.0804, None),
    (1.072838, 0.0352, (1.83481, 42.73)),
    (-1.487902, 0.0204, None),
    (-1.137359, 0.0201, (1.6398, 34.46)),  # 20
    (1.137358, 0.2672, None),
    (INF, 0.0101, (1.5168, 64.2)),
    (INF, 0.002, None),
    (INF, 0.0131, (1.5168, 64.2)),
    (INF, 0.0586, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9612426B2/example-1")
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
