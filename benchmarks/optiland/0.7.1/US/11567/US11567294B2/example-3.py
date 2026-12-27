"""US11567294B2/example-3: camera lens, 7 elements, 20 mm, f/1.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 20 / 1.21

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.853, 2.9604, (1.70504, 53.34)),  # 1
    (39.9743, 0.2367, None),
    (11.9347, 3.9228, (1.8583, 40.15)),
    (278.6576, 0.802, (1.74591, 25.96)),
    (7.9457, 2.2999, None),  # 5
    (INF, 0.9238, None),  # 6: stop
    (-314.3973, 0.7949, (1.73995, 26.96)),
    (7.313, 3.9317, (1.8234, 42.16)),
    (-83.5921, 0.2357, None),
    (31.4646, 4.2352, (1.89607, 34.68)),  # 10
    (-97.4972, 2.4179, None),
    (-17.5007, 0.9429, (1.57718, 58.85)),
    (INF, 0.8261, None),
    (INF, 4.354, (1.48317, 69.78)),
    (INF, 0.000975, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A19
    1: (0.0, 1.43893419237e-19, 2.12849975398e-04, -8.16658492508e-05, -3.5403222421e-06, 5.05467163146e-06, -1.01032273184e-07, -1.66913940701e-07, 4.94688991501e-09, 3.37381163171e-09, -7.33642653974e-11, -4.25516278153e-11, 3.91047816736e-13, 3.13358741738e-13, -1.20149037735e-16, -1.04547295535e-15, 0.0, 0.0),
    2: (0.0, 0.0, 2.97229517094e-04, -9.31943300439e-05, -1.28210385667e-05, 7.69699855292e-06, 3.64238695722e-07, -3.43068562146e-07, -4.77229208804e-09, 8.84783422262e-09, 2.62815966372e-12, -1.32015009338e-10, 5.37311231559e-13, 1.05892387792e-12, -3.72423272797e-15, -3.53756579649e-15, 0.0, 0.0),
    12: (0.0, -9.5939421349e-20, 6.07815592893e-04, -8.42754899347e-04, -2.5470371645e-04, 1.72722869041e-04, 3.44089292748e-05, -1.82946244826e-05, -3.38715093603e-06, 1.14915180683e-06, 2.23736978045e-07, -4.40938655253e-08, -8.9829890737e-09, 1.00743076039e-09, 1.91837758272e-10, -1.24134358494e-11, -1.64315906945e-12, 6.18344266886e-14),
    13: (0.0, -4.10957120339e-19, 3.19318449431e-04, -6.59892094466e-04, -1.7035013447e-04, 1.25221669559e-04, 2.04394894248e-05, -1.35988060087e-05, -1.38858567448e-06, 8.43780390507e-07, 6.10692171735e-08, -3.13611331241e-08, -1.7244892868e-09, 6.89432817292e-10, 2.76803295001e-11, -8.25331029575e-12, -1.8658363777e-13, 4.13803920367e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11567294B2/example-3")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[11:-1])
)
print(json.dumps(out))
