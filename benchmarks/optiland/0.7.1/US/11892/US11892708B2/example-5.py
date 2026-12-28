"""US11892708B2/example-5: wide-angle lens, 11 elements, 3.02 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 3.02 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (21.335, 1.1, (2.001, 29.1)),  # 1
    (7.424, 6.76, None),
    (286.662, 0.6, (2.001, 29.1)),
    (12.363, 4.48, None),
    (-12.962, 0.6, (1.883, 40.8)),  # 5
    (18.337, 1.15, None),
    (31.801, 3.11, (1.84666, 23.9)),
    (-12.417, 3.47, None),
    (INF, 10.0, (1.51633, 64.1)),
    (INF, 6.85, None),  # 10
    (INF, 0.15, None),  # 11: stop
    (26.581, 0.8, (1.883, 40.8)),
    (8.264, 0.15, None),
    (8.47, 4.38, (1.54072, 47.2)),
    (-13.128, 2.17, None),  # 15
    (INF, 10.0, (1.51633, 64.1)),
    (INF, 1.03, None),
    (9.163, 2.19, (1.43875, 94.7)),
    (-230.699, 0.13, None),
    (23.408, 0.5, (2.001, 29.1)),  # 20
    (6.789, 3.52, (1.497, 81.5)),
    (-14.303, 0.15, None),
    (-50.245, 0.5, (2.001, 29.1)),
    (11.044, 2.7, (1.8081, 22.8)),
    (-33.265, 13.5, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11892708B2/example-5")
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
