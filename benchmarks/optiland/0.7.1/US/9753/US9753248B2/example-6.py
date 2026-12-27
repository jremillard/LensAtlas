"""US9753248B2/example-6: camera lens, 5 elements, 4.63 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.63 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.9764, 1.15, (1.755, 52.3)),  # 1
    (3.0503, 2.17, None),
    (7.518, 3.9, (1.83481, 42.7)),
    (-6.2318, -0.1, None),
    (INF, 2.02, None),  # 5: stop
    (-2.4707, 0.74, (1.6336, 23.6)),
    (6.493, 0.15, None),
    (4.244, 1.76, (1.53114, 55.4)),
    (-6.0476, 0.27, None),
    (3.7628, 1.78, (1.53114, 55.4)),  # 10
    (INF, 3.5, None),
    (INF, 1.4, (1.5168, 64.2)),
    (INF, 0.9056, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (-1.0, -4.9586569e-03, 1.0823754e-02, 6.1268923e-04, -1.0396025e-03, -2.584586e-04, 1.0907008e-04, 5.6917496e-05, -3.7765952e-05),
    7: (-1.0, -1.5362872e-02, -3.1531385e-04, 2.2613884e-03, -2.3044412e-04, -1.3816268e-05, -1.5623971e-04, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, -1.1550375e-02, 4.9063863e-03, -3.8403142e-04, -2.1218225e-04, -9.9440351e-05, 1.7576244e-05, 4.9050452e-05, -1.6379459e-05),
    9: (1.0314934, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.0, -7.1794512e-04, -7.6284543e-03, 1.076366e-03, 2.7782644e-04, -1.2290478e-04, 1.590593e-05, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9753248B2/example-6")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
