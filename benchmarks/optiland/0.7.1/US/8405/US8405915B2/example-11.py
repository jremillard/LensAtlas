"""US8405915B2/example-11: camera lens, 21 elements, 81.6 mm, f/4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 28
EPD = 81.6 / 4.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (131.3733, 3.1, (1.79952, 42.3)),  # 1
    (77.942, 8.0, (1.49782, 82.6)),
    (590.7966, 0.1, None),
    (100.3294, 7.4, (1.49782, 82.6)),
    (-2177.7042, 14.3225, None),  # 5
    (91.1424, 2.8, (1.84666, 23.8)),
    (67.499, 7.2, (1.58913, 61.2)),
    (298.4027, 2.4826, None),
    (1907.8176, 1.9, (1.816, 46.6)),
    (67.8056, 2.9, None),  # 10
    (-232.6022, 1.9, (1.755, 52.3)),
    (34.7446, 6.4, (1.80809, 22.8)),
    (-1904.1548, 1.9, None),
    (-87.0849, 1.9, (1.816, 46.6)),
    (64.3866, 49.8066, None),  # 15
    (141.9402, 5.5, (1.6968, 55.5)),
    (-75.2679, 0.2, None),
    (62.4433, 7.7, (1.603, 65.5)),
    (-64.231, 2.3, (1.84666, 23.8)),
    (-1049.2013, 0.1, None),  # 20
    (64.3458, 2.9, (1.58913, 61.2)),
    (87.5547, 7.093, None),
    (264.147, 2.5, (1.7552, 27.5)),
    (61.286, 3.3, None),
    (-74.2176, 2.3, (1.744, 44.8)),  # 25
    (36.8899, 3.2, (1.84666, 23.8)),
    (-657.2884, 4.1, None),
    (INF, 29.0316, None),  # 28: stop
    (24.0787, 4.0, (1.48749, 70.5)),
    (62.2885, 5.2, None),  # 30
    (53.5194, 1.6, (1.7552, 27.5)),
    (18.016, 7.3, (1.48749, 70.5)),
    (-47.529, 7.1, None),
    (-24.4743, 1.4, (1.795, 45.3)),
    (24.4905, 6.1, (1.7552, 27.5)),  # 35
    (-49.8657, 55.109587, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8405915B2/example-11")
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
