"""US8405915B2/example-2: camera lens, 21 elements, 81.6 mm, f/4.6. Optiland 0.7.1.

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
    (176.1767, 3.1, (1.79952, 42.3)),  # 1
    (83.701, 8.5, (1.49782, 82.6)),
    (-8152.7306, 0.1, None),
    (90.6185, 7.8, (1.49782, 82.6)),
    (28397.549, 15.0817, None),  # 5
    (92.6435, 2.8, (1.84666, 23.8)),
    (69.3835, 9.5, (1.58913, 61.2)),
    (274.24, 2.0, None),
    (185.3195, 1.9, (1.816, 46.6)),
    (40.1404, 4.6, None),  # 10
    (-102.8423, 1.9, (1.755, 52.3)),
    (40.3224, 6.1, (1.80809, 22.8)),
    (-266.3547, 2.3, None),
    (-61.0923, 1.9, (1.816, 46.6)),
    (554.0525, 50.1722, None),  # 15
    (585.3312, 4.2, (1.6968, 55.5)),
    (-80.8093, 0.2, None),
    (55.237, 7.4, (1.603, 65.5)),
    (-84.0213, 2.3, (1.84666, 23.8)),
    (-1893.0691, 0.1, None),  # 20
    (60.6406, 2.9, (1.58913, 61.2)),
    (147.6093, 2.0, None),
    (81.2576, 2.5, (1.7552, 27.5)),
    (46.0346, 3.3, None),
    (-103.3563, 2.3, (1.744, 44.8)),  # 25
    (42.0032, 2.9, (1.84666, 23.8)),
    (245.2611, 4.1, None),
    (INF, 22.6871, None),  # 28: stop
    (37.4902, 3.4, (1.48749, 70.5)),
    (128.4907, 12.2, None),  # 30
    (62.3471, 1.6, (1.7552, 27.5)),
    (23.3504, 5.8, (1.48749, 70.5)),
    (-62.7817, 10.9546, None),
    (-32.6512, 1.4, (1.795, 45.3)),
    (35.0907, 5.0, (1.7552, 27.5)),  # 35
    (-70.7458, 55.07608, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8405915B2/example-2")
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
