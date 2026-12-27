"""US12831104B2/example-4: camera lens, 13 elements, 84.453 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 84.453 / 1.24

ROWS = [  # radius, thickness, (index, Abbe number)
    (73.2143, 10.224, (1.8929, 20.36)),  # 1
    (453.036, 0.1, None),
    (54.5976, 9.054, (1.5503, 75.49)),
    (258.6524, 1.0, (1.7283, 28.46)),
    (39.1638, 1.66, None),  # 5
    (45.1558, 12.609, (1.5928, 68.62)),
    (-100.3906, 1.0, (1.9229, 20.88)),
    (119.0758, 4.0, None),
    (INF, 2.0, None),  # 9: stop
    (361.2899, 1.0, (1.553, 55.07)),  # 10
    (47.0735, 21.625, None),
    (-36.425, 1.3, (1.6398, 34.47)),
    (-49.6895, 0.1, None),
    (-131.6092, 5.891, (1.7292, 54.67)),
    (-54.7849, 0.1, None),  # 15
    (50.6772, 14.609, (1.7725, 49.6)),
    (-230.5704, 2.0, None),
    (113.4024, 1.0, (1.8081, 22.74)),
    (52.3424, 9.109, None),
    (89.2568, 1.0, (1.9229, 20.88)),  # 20
    (36.4463, 0.1, None),
    (36.3836, 9.726, (1.9591, 17.47)),
    (183.6004, 8.074, None),
    (-38.1283, 1.0, (1.7408, 27.79)),
    (-98.0949, 9.13, None),  # 25
    (INF, 1.6, (1.5168, 63.88)),
    (INF, 1.009333, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12831104B2/example-4")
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
