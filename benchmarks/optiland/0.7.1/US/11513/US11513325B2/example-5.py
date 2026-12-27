"""US11513325B2/example-5: wide-angle lens, 22 elements, -9.702 mm, f/2.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 33
EPD = -9.702 / 2.49
HALF_FIELD = 45.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (62.5419, 4.0, (1.90366, 31.3)),  # 1
    (43.403, 0.2, None),
    (43.4247, 3.0, (1.92286, 20.9)),
    (28.6077, 13.4475, None),
    (142.0402, 2.5, (1.59349, 67)),  # 5
    (16.6602, 40.1971, None),
    (-190.8763, 5.0, (1.497, 81.6)),
    (-29.8776, 0.2, None),
    (119.7205, 9.4883, (1.497, 81.6)),
    (-36.9004, 0.3864, None),  # 10
    (-42.0613, 2.0, (1.5927, 35.4)),
    (55.7856, 4.0703, None),
    (113.8007, 9.7742, (1.497, 81.6)),
    (-43.5237, 19.4083, None),
    (64.1031, 16.1471, (1.497, 81.6)),  # 15
    (-64.1031, 0.2, None),
    (-74.1266, 2.5, (1.64769, 33.8)),
    (59.0095, 14.508, None),
    (162.7346, 11.0922, (1.80809, 22.8)),
    (-96.5592, 0.2, None),  # 20
    (51.0562, 10.2463, (1.80809, 22.8)),
    (190.7509, 24.4907, None),
    (-71.7737, 5.0, (1.48749, 70.4)),
    (-46.9837, 0.2693, None),
    (-54.8248, 2.0, (1.72825, 28.3)),  # 25
    (54.8248, 78.9827, None),
    (5260.5406, 11.0, (1.673, 38.3)),
    (-82.9715, 60.1473, None),
    (129.0874, 2.2, (1.48749, 70.4)),
    (64.3392, 10.0, None),  # 30
    (96.6177, 7.0, (1.5927, 35.4)),
    (-747.9579, 55.0, None),
    (INF, 56.8849, None),  # 33: stop
    (131.5079, 2.2, (1.738, 32.3)),
    (65.307, 3.7153, None),  # 35
    (100.5243, 10.6122, (1.4586, 90.2)),
    (-53.3112, 0.2, None),
    (-78.1518, 2.2, (1.738, 32.3)),
    (78.1518, 1.012, None),
    (90.6328, 13.059, (1.4586, 90.2)),  # 40
    (-47.2382, 0.8609, None),
    (-45.4618, 2.2, (1.738, 32.3)),
    (-68.2875, 0.2, None),
    (74.3069, 8.0, (1.8042, 46.5)),
    (-1234.88, 16.2, None),  # 45
    (INF, 91.0, (1.5168, 64.2)),
    (INF, 1.0, None),
    (INF, 1.0, (1.47401, 65.4)),
    (INF, 1.0, None),
    (INF, 3.0, (1.50847, 61.2)),  # 50
    (INF, 0.990625, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11513325B2/example-5")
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
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
