"""US11703661B2/example-1: telephoto lens, 17 elements, 102.15 mm, f/3.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 102.15 / 3.24

ROWS = [  # radius, thickness, (index, Abbe number)
    (180.313, 6.92, (1.6779, 55.3)),  # 1
    (-152.96, 0.15, None),
    (61.88, 5.72, (1.734, 51.5)),
    (206.744, 5.29, None),
    (-146.162, 1.8, (1.72825, 28.5)),  # 5
    (49.555, 1.6, None),
    (53.144, 4.3, (1.497, 81.5)),
    (-510.338, 0.3, None),
    (79.83, 5.32, (1.53775, 74.7)),
    (-158.221, 1.5, None),  # 10
    (-135.574, 1.4, (1.713, 53.9)),
    (37.561, 4.6, None),
    (-117.058, 1.35, (1.62299, 58.2)),
    (37.639, 3.08, (1.78472, 25.7)),
    (439.165, 28.37, None),  # 15
    (INF, 2.14, None),
    (INF, 0.5, None),  # 17: stop
    (108.731, 4.97, (1.6935, 50.8)),
    (-69.916, 0.5, None),
    (100.472, 5.44, (1.618, 63.3)),  # 20
    (-52.788, 1.9, (1.8515, 40.8)),
    (-100.215, 8.36, None),
    (-51.096, 1.45, (1.95375, 32.3)),
    (89.584, 8.5, None),
    (94.262, 4.52, (1.6134, 44.3)),  # 25
    (-45.409, 21.92, None),
    (197.018, 5.19, (1.717, 47.9)),
    (-33.815, 1.6, (2.001, 29.1)),
    (-309.84, 3.0, None),
    (-69.269, 1.5, (1.762, 40.1)),  # 30
    (33.742, 5.34, (2.001, 29.1)),
    (100.172, 10.0, None),
    (INF, 1.26, (1.51633, 64)),
    (INF, 3.95, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11703661B2/example-1")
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
