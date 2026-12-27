"""US10241306B2/example-3: telephoto lens, 18 elements, 392.037 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 392.037 / 4.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (264.623, 11.1, (1.48749, 70.23)),  # 1
    (20014.598, 47.691, None),
    (81.993, 13.0, (1.43875, 94.66)),
    (311.789, 44.61, None),
    (184.543, 3.2, (1.788, 47.37)),  # 5
    (50.778, 10.6, (1.43875, 94.66)),
    (294.443, 1.286, None),
    (93.447, 9.8, (1.43875, 94.66)),
    (-128.595, 2.9, (1.755, 52.32)),
    (232.754, 49.393, None),  # 10
    (72.189, 5.8, (1.56732, 42.82)),
    (-80.817, 2.0, (1.91082, 35.25)),
    (-194.303, 3.0, None),
    (INF, 20.323, None),  # 14: stop
    (657.445, 2.079, (1.8081, 22.76)),  # 15
    (-100.323, 0.792, (1.713, 53.87)),
    (30.352, 23.862, None),
    (33.984, 5.346, (1.43875, 94.66)),
    (-92.054, 3.871, None),
    (369.045, 2.426, (1.92286, 20.88)),  # 20
    (-53.903, 0.891, (1.618, 63.4)),
    (23.158, 3.881, None),
    (-36.33, 0.891, (1.6968, 55.53)),
    (46.784, 3.277, None),
    (56.274, 7.96, (1.74951, 35.33)),  # 25
    (-23.449, 1.782, (1.92286, 20.88)),
    (-79.583, 0.297, None),
    (59.359, 8.544, (1.61293, 37)),
    (-27.503, 2.277, (1.92286, 20.88)),
    (-47.248, 34.684928, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10241306B2/example-3")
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
