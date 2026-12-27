"""US9952405B2/example-6: camera lens, 10 elements, 62.41 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 62.41 / 2.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (32.0807, 4.16, (1.95375, 32.32)),  # 1
    (64.9141, 0.13, None),
    (20.9422, 5.21, (1.48749, 70.24)),
    (109.2184, 0.05, None),
    (91.5454, 1.59, (1.69895, 30.13)),  # 5
    (15.4158, 7.378, None),
    (INF, 11.7, None),  # 7: stop
    (-18.8939, 2.39, (1.59282, 68.62)),
    (-15.9781, 1.05, (1.5927, 35.31)),
    (-37.0896, 0.68, None),  # 10
    (-58.4714, 4.13, (1.788, 47.37)),
    (-32.2205, 0.09, None),
    (-152.8444, 4.2, (1.816, 46.62)),
    (-38.271, 1.29, None),
    (97.9518, 6.94, (1.6968, 55.53)),  # 15
    (-52.325, 1.49, (1.60342, 38.03)),
    (133.4858, 4.87, None),
    (-120.0034, 1.48, (1.755, 52.32)),
    (3200.1859, 27.7298, None),
    (INF, 3.0, (1.5168, 64.2)),  # 20
    (INF, 0.5692, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9952405B2/example-6")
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[18:-1])
)
print(json.dumps(out))
