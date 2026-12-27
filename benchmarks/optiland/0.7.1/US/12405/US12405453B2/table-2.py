"""US12405453B2/table-2: telephoto lens, 25 elements, 1180.1 mm, f/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 1180.1 / 8

ROWS = [  # radius, thickness, (index, Abbe number)
    (202.979, 13.85, (1.59349, 67)),  # 1
    (1146.213, 159.36, None),
    (112.201, 13.48, (1.43387, 95.1)),
    (-294.589, 0.08, None),
    (-285.813, 2.03, (1.8061, 33.3)),  # 5
    (95.724, 0.64, None),
    (85.744, 9.7, (1.43387, 95.1)),
    (383.2, 41.51, None),
    (80.052, 5.75, (1.8081, 22.8)),
    (167.608, 0.15, None),  # 10
    (91.557, 2.26, (1.7725, 49.6)),
    (45.827, 10.97, (1.43875, 94.7)),
    (202.203, 20.88, None),
    (INF, 5.0, None),  # 14: stop
    (2486.0, 2.0, (1.59349, 67)),  # 15
    (68.618, 36.49, None),
    (155.135, 1.8, (1.89286, 20.4)),
    (60.697, 5.22, (1.70154, 41.2)),
    (-150.303, 8.04, None),
    (64.876, 3.66, (1.85478, 24.8)),  # 20
    (-242.07, 1.45, (1.618, 63.4)),
    (33.397, 4.39, None),
    (-100.746, 1.1, (1.816, 46.6)),
    (149.076, 5.0, None),
    (48.596, 3.17, (1.74077, 27.8)),  # 25
    (-404.782, 1.18, None),
    (138.695, 2.77, (1.71736, 29.5)),
    (-130.959, 0.86, (1.92286, 20.9)),
    (419.022, 1.92, None),
    (-162.632, 1.4, (1.91082, 35.2)),  # 30
    (79.849, 6.02, (1.53775, 74.7)),
    (-65.599, 3.25, None),
    (-75.659, 1.2, (1.816, 46.6)),
    (55.017, 10.05, (1.65412, 39.7)),
    (-32.781, 0.87, None),  # 35
    (-28.199, 1.5, (1.59522, 67.7)),
    (33.147, 9.51, (1.51823, 58.9)),
    (-27.446, 0.38, None),
    (-33.252, 1.2, (1.703, 52.4)),
    (82.476, 0.3, None),  # 40
    (69.62, 8.05, (1.71736, 29.5)),
    (-28.138, 1.2, (1.92286, 20.9)),
    (-103.166, 140.36, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12405453B2/table-2")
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
