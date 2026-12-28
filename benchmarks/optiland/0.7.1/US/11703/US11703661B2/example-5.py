"""US11703661B2/example-5: telephoto lens, 17 elements, 100 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 100 / 2.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (135.888, 6.84, (1.72369, 53)),  # 1
    (-115.562, 0.15, None),
    (61.428, 3.38, (1.75473, 50.2)),
    (187.686, 2.63, None),
    (-135.294, 1.8, (1.76718, 26.7)),  # 5
    (49.929, 1.6, None),
    (50.07, 4.92, (1.497, 81.5)),
    (-192.389, 0.3, None),
    (82.266, 3.38, (1.53775, 74.7)),
    (-287.607, 1.5, None),  # 10
    (-113.832, 1.4, (1.70918, 54.4)),
    (34.188, 4.6, None),
    (-103.7, 1.35, (1.66449, 55.4)),
    (34.735, 4.0, (1.81005, 22.8)),
    (458.768, 29.4, None),  # 15
    (INF, 2.14, None),
    (INF, 0.5, None),  # 17: stop
    (96.696, 4.58, (1.73793, 51.7)),
    (-81.642, 0.5, None),
    (99.748, 6.46, (1.618, 63.3)),  # 20
    (-43.552, 1.9, (1.77125, 29)),
    (-93.348, 8.15, None),
    (-51.925, 1.45, (1.952, 33.1)),
    (76.545, 9.2, None),
    (138.178, 4.84, (1.66343, 33.5)),  # 25
    (-42.688, 26.23, None),
    (304.844, 5.4, (1.51702, 56.5)),
    (-30.611, 1.6, (2.001, 29.1)),
    (-159.422, 3.0, None),
    (-69.902, 1.5, (1.73865, 28.7)),  # 30
    (33.51, 5.89, (2.001, 29.1)),
    (264.92, 10.0, None),
    (INF, 1.26, (1.51633, 64)),
    (INF, 4.95, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11703661B2/example-5")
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
# From surface 32, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[31:-1])
)
print(json.dumps(out))
