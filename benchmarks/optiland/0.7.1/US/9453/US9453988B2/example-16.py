"""US9453988B2/example-16: camera lens, 6 elements, 4.44 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.44 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (19.9928, 0.9, (1.755, 52.3)),  # 1
    (3.3988, 2.96789, None),
    (10.3382, 3.55001, (1.83481, 42.7)),
    (-6.973, -0.1, None),
    (INF, 1.34748, None),  # 5: stop
    (-99.9998, 0.695, (1.6336, 23.6)),
    (3.6176, 0.5, None),
    (13.4972, 2.1, (1.53114, 55.4)),
    (-4.2196, 0.18, None),
    (6.5268, 2.25176, (1.53114, 55.4)),  # 10
    (-14.9943, 0.80671, None),
    (-7.8118, 0.7, (1.6336, 23.6)),
    (INF, 0.05, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 2.85953, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (0.0, 1.5964733e-02, -6.3085125e-02, 2.4196158e-02, -2.619202e-03, -8.7978365e-05, 1.0847608e-05, 0.0, 0.0),
    7: (-1.0, -1.6724999e-03, -2.9725092e-02, -1.1728886e-02, 2.0269519e-02, -7.4422027e-03, 8.25392e-04, 7.7273291e-05, -1.4400348e-05),
    8: (0.0, 0.0, 3.8856805e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 0.0, 7.7692601e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.0, 1.7651962e-03, -1.3601092e-03, 5.7383139e-03, -3.5339743e-03, 9.007873e-04, -7.661079e-05, 0.0, 0.0),
    11: (0.0, 7.1038403e-03, -2.147648e-02, 1.3957046e-02, -5.3293377e-03, 1.1965807e-03, -9.987542e-05, 0.0, 0.0),
    12: (-1.0, -2.523596e-02, 3.5222796e-02, -3.5415311e-02, 1.7481625e-02, -4.3801543e-03, 4.4249238e-04, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9453988B2/example-16")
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
