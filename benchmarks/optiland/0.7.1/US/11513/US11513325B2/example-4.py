"""US11513325B2/example-4: wide-angle lens, 22 elements, -9.002 mm, f/2.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 33
EPD = -9.002 / 2.49
HALF_FIELD = 45.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (58.2907, 3.5, (1.90366, 31.3)),  # 1
    (30.4627, 9.8736, None),
    (74.2312, 2.5, (1.8042, 46.5)),
    (20.1829, 4.0213, None),
    (27.5357, 2.0, (1.59349, 67)),  # 5
    (16.5929, 33.0314, None),
    (1306.6561, 2.5, (1.497, 81.6)),
    (-33.583, 5.2158, None),
    (163.2033, 5.0, (1.497, 81.6)),
    (-24.4991, 0.8772, None),  # 10
    (-25.3778, 2.0, (1.5927, 35.4)),
    (58.3979, 3.3992, None),
    (283.0726, 6.691, (1.497, 81.6)),
    (-29.8565, 24.4941, None),
    (60.1153, 13.6155, (1.497, 81.6)),  # 15
    (-60.1153, 0.3656, None),
    (-72.4751, 2.5, (1.64769, 33.8)),
    (53.4388, 7.9745, None),
    (251.5142, 9.5611, (1.80809, 22.8)),
    (-67.4823, 2.1032, None),  # 20
    (54.3681, 10.0, (1.80809, 22.8)),
    (456.193, 25.1331, None),
    (-95.9665, 5.0, (1.48749, 70.4)),
    (-40.635, 0.2954, None),
    (-47.8971, 2.0, (1.72825, 28.3)),  # 25
    (47.8971, 64.2537, None),
    (-1901.1433, 11.0, (1.673, 38.3)),
    (-70.9752, 87.2549, None),
    (129.521, 2.2, (1.48749, 70.4)),
    (69.3516, 6.4706, None),  # 30
    (106.6822, 6.0, (1.5927, 35.4)),
    (-404.6206, 59.1487, None),
    (INF, 62.6265, None),  # 33: stop
    (137.5982, 2.2, (1.738, 32.3)),
    (67.9486, 3.5029, None),  # 35
    (107.8962, 9.2612, (1.4586, 90.2)),
    (-53.8145, 0.2, None),
    (-80.6117, 2.2, (1.738, 32.3)),
    (80.6117, 0.4, None),
    (90.3815, 11.2669, (1.4586, 90.2)),  # 40
    (-47.7429, 2.5096, None),
    (-44.2595, 2.2, (1.738, 32.3)),
    (-67.2888, 0.2, None),
    (73.0875, 8.0, (1.8042, 46.5)),
    (-1277.586, 16.3807, None),  # 45
    (INF, 91.0, (1.5168, 64.2)),
    (INF, 1.0, None),
    (INF, 1.0, (1.47401, 65.4)),
    (INF, 1.0, None),
    (INF, 3.0, (1.50847, 61.2)),  # 50
    (INF, 0.988977, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11513325B2/example-4")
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
