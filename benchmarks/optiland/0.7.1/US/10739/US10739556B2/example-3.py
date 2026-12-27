"""US10739556B2/example-3: telephoto lens, 15 elements, 242.475 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 242.475 / 4.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (240.83579, 5.856, (1.48749, 70.24)),  # 1
    (-438.6026, 0.24, None),
    (72.43191, 10.738, (1.497, 81.54)),
    (-438.58802, 2.172, (1.66687, 58.16)),
    (104.01262, 0.289, None),  # 5
    (50.3697, 4.283, (1.51742, 52.43)),
    (34.88005, 9.594, (1.497, 81.54)),
    (78.78298, 6.939, None),
    (53.17916, 3.526, (2.00069, 25.46)),
    (77.81585, 2.05, (1.834, 37.34)),  # 10
    (35.11509, 16.665, None),
    (44.92113, 1.144, (1.58144, 40.75)),
    (28.72721, 7.67, (1.497, 81.54)),
    (356.04089, 10.167, None),
    (INF, 5.412, None),  # 15: stop
    (-438.63193, 1.089, (1.91082, 35.25)),
    (41.77814, 2.615, None),
    (-88.58014, 1.793, (1.64, 60.08)),
    (30.42554, 4.002, (1.80518, 25.42)),
    (189.70353, 1.253, None),  # 20
    (83.37183, 0.961, (1.89286, 20.36)),
    (39.60945, 9.682, (1.67003, 47.23)),
    (-94.19744, 25.624, None),
    (136.55297, 3.58, (1.65818, 32.99)),
    (-1554.5869, 83.028, None),  # 25
    (INF, 3.2, (1.5168, 64.2)),
    (INF, 0.004, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10739556B2/example-3")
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
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[24:-1])
)
print(json.dumps(out))
