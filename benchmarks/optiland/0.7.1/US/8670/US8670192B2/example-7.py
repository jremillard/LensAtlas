"""US8670192B2/example-7: camera lens, 5 elements, 4.91 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.91 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-24.3012, 1.196, (1.6228, 57.1)),  # 1
    (3.3097, 1.2988, None),
    (5.2743, 3.4851, (1.804, 46.6)),
    (-7.7963, 0.772, None),
    (INF, 1.9123, None),  # 5: stop
    (-2.4768, 0.7, (1.61396, 25.5)),
    (6.4983, 0.15, None),
    (3.4756, 1.5959, (1.53389, 56)),
    (-23.866, 0.2, None),
    (3.0156, 1.6, (1.53389, 56)),  # 10
    (-17.0, 4.0, None),
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 0.6168, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (-1.0, 1.8060422e-02, 4.3920273e-03, -4.4064162e-03, -1.4913778e-03, -7.2171899e-05, 1.7712384e-04, 2.7234499e-05, -7.9861424e-05),
    7: (-1.0, 1.2342086e-02, -5.0550314e-03, -2.3265026e-03, -8.3807177e-04, -1.6877145e-04, -1.0984769e-05, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, -1.7718615e-03, 2.7619887e-03, -1.1632161e-04, -2.7228007e-05, -1.0536088e-06, 3.2548557e-06, -6.8527398e-06, 8.874211e-06),
    9: (-6.247, -1.9154239e-02, 1.8201555e-03, 5.2807537e-06, -8.3870612e-06, 1.4996534e-04, 1.2553928e-04, 0.0, 0.0),
    10: (-1.0, -1.1200433e-02, -1.9629633e-03, -2.4476728e-04, 1.8593513e-05, 1.1328883e-04, 3.0560554e-05, 0.0, 0.0),
    11: (-1.0, 1.2080429e-02, 1.827807e-03, -3.5937889e-04, -3.874475e-04, -4.2254006e-05, 9.5125218e-05, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8670192B2/example-7")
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
