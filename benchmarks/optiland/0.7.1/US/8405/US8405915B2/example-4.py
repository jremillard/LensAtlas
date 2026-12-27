"""US8405915B2/example-4: camera lens, 20 elements, 81.6 mm, f/4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 26
EPD = 81.6 / 4.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (126.2852, 3.3, (1.79952, 42.3)),  # 1
    (79.626, 10.6, (1.49782, 82.5)),
    (-541.0387, 0.1, None),
    (94.046, 3.7, (1.49782, 82.5)),
    (141.4849, 11.6537, None),  # 5
    (84.8758, 3.0, (1.84666, 23.8)),
    (57.932, 10.0, (1.58913, 61.2)),
    (885.9292, 2.0226, None),
    (862.8124, 2.0, (1.795, 45.3)),
    (48.1688, 4.0, None),  # 10
    (-176.6867, 2.0, (1.741, 52.7)),
    (34.0469, 6.7, (1.84666, 23.8)),
    (-305.808, 4.2, None),
    (-74.2246, 2.0, (1.816, 46.6)),
    (181.5933, 51.8351, None),  # 15
    (111.3175, 3.9, (1.62299, 58.2)),
    (-203.7316, 0.1, None),
    (52.5848, 7.0, (1.48749, 70.5)),
    (-64.132, 2.0, (1.7552, 27.5)),
    (289.7602, 0.5, None),  # 20
    (54.1239, 4.8, (1.48749, 70.5)),
    (-195.6914, 2.4769, None),
    (-89.0244, 1.8, (1.60311, 60.7)),
    (24.8548, 3.0, (1.70154, 41.2)),
    (45.6872, 7.6, None),  # 25
    (INF, 16.2448, None),  # 26: stop
    (64.6827, 3.5, (1.48749, 70.5)),
    (-104.5194, 0.1, None),
    (51.5479, 1.5, (1.834, 37.2)),
    (32.0407, 4.7, (1.48749, 70.5)),  # 30
    (-120.2933, 21.1668, None),
    (-35.115, 1.5, (1.804, 46.6)),
    (45.0203, 4.0, (1.72825, 28.5)),
    (-135.5442, 54.999732, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8405915B2/example-4")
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
