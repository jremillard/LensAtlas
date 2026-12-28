"""US11209629B2/embodiment-2: miniature camera lens, 7 elements, 4.057 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.057 / 1.6
HALF_FIELD = 39.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.311, None),  # 1: stop
    (2.124, 0.45, (1.5473, 55.81)),
    (5.339, 0.28, None),
    (8.787, 0.54, (1.5473, 55.81)),
    (-2.873, 0.069, None),  # 5
    (-7.343, 0.225, (1.6464, 23.54)),
    (6.7, 0.393, None),
    (-3.29, 0.31, (1.5473, 55.81)),
    (-3.494, 0.099, None),
    (-5.408, 0.323, (1.7114, 30.23)),  # 10
    (-6.724, 0.118, None),
    (2.117, 0.377, (1.7114, 30.23)),
    (2.474, 0.404, None),
    (3.37, 0.761, (1.5473, 55.81)),
    (1.718, 0.409, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.293, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.053913, -4.8109e-02, 7.9839e-02, -1.3347e-01, 1.3297e-01, -7.4605e-02, 1.416e-02, 1.4039e-03, 1.8145e-03, -1.0472e-03),
    3: (4.5045, -5.8914e-02, 3.8093e-02, 8.5366e-04, -8.472e-03, -4.6106e-03, 7.9342e-04, 3.2514e-03, 6.1453e-04, -8.4337e-04),
    4: (41.347, -9.1566e-02, 9.043e-02, -1.2716e-02, -5.7694e-02, 5.3236e-02, -5.0789e-03, -2.8685e-02, 2.1359e-02, -4.6786e-03),
    5: (-42.767, 5.0933e-03, 4.0267e-02, -1.6228e-01, 1.2928e-01, -4.3923e-02, 1.0557e-02, -2.8421e-03, -1.2465e-03, 9.4327e-04),
    6: (-665.4, 2.3142e-01, -1.0695e-01, -2.9127e-01, 3.1825e-01, -1.6339e-01, 1.0078e-01, -5.9039e-02, 1.921e-02, -2.6108e-03),
    7: (16.388, 1.5391e-01, -1.1171e-03, -3.9155e-01, 5.1219e-01, -3.4721e-01, 1.449e-01, -2.9113e-02, 1.0401e-03, -1.9149e-04),
    8: (5.8205, -3.5574e-02, 5.7856e-02, 2.5136e-02, 9.8196e-03, -2.1951e-02, 3.2873e-03, 2.3996e-03, 3.6398e-03, -1.9392e-03),
    9: (4.7482, -1.219e-01, 1.2659e-01, -5.5393e-02, 2.7135e-02, 1.3088e-02, -1.7201e-02, 5.35e-03, 2.0036e-04, -5.1673e-04),
    10: (3.5808, 6.5534e-02, -2.2072e-02, -8.2328e-02, 1.2888e-01, -6.9022e-02, 7.4283e-03, 2.0514e-03, 1.9648e-03, -8.9882e-04),
    11: (9.7839, 3.0554e-02, -8.2083e-02, 7.1976e-02, -3.8721e-02, 1.166e-02, -1.6453e-03, 2.0481e-04, 7.458e-06, -1.7478e-05),
    12: (-13.317, 9.5283e-03, -9.1212e-02, 6.0357e-02, -3.0279e-02, 7.3823e-03, -1.5423e-04, -2.9456e-05, -4.4238e-05, 5.3842e-06),
    13: (-17.146, -5.3738e-05, -3.4093e-02, 9.7445e-03, -9.0103e-04, -3.0883e-06, -2.587e-06, 2.6536e-07, -5.9262e-08, 5.1222e-08),
    14: (-14.624, -1.8751e-01, 7.2535e-02, -1.5415e-02, 1.4029e-03, -2.367e-05, 2.8378e-07, 1.1906e-06, 9.6995e-08, -4.6832e-08),
    15: (-0.67214, -1.9495e-01, 8.1151e-02, -2.7396e-02, 6.0465e-03, -8.3151e-04, 6.587e-05, -2.7593e-06, 7.3531e-08, -2.5936e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11209629B2/embodiment-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [0.0, *terms],  # starts with r^2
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
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
