"""US11914107B2/embodiment-3: miniature camera lens, 9 elements, 6.734 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.734 / 1.7
HALF_FIELD = 41.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.769, None),  # 1: stop
    (2.954, 0.728, (1.5444, 56.43)),
    (3.607, 0.054, None),
    (3.764, 0.426, (1.5444, 56.43)),
    (10.975, 0.208, None),  # 5
    (5.979, 0.3, (1.68, 18.4)),
    (4.114, 0.581, None),
    (17.923, 0.546, (1.5444, 56.43)),
    (44.09, 0.354, None),
    (37.775, 0.401, (1.5444, 56.43)),  # 10
    (-9.401, 0.162, None),
    (-4.784, 0.38, (1.6023, 28.29)),
    (-19.749, 0.306, None),
    (-15.448, 0.4, (1.68, 18.4)),
    (-13.266, 0.055, None),  # 15
    (3.644, 0.666, (1.5444, 56.43)),
    (67.134, 1.413, None),
    (-7.388, 0.632, (1.5444, 56.43)),
    (4.188, 0.5, None),
    (INF, 0.21, (1.5168, 64.17)),  # 20
    (INF, 0.178, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.068168, -7.4225e-04, 4.303e-04, -1.1083e-04, 3.9696e-05, -6.5848e-06, 0.0, 0.0, 0.0, 0.0),
    3: (-6.6345, -3.4748e-03, 4.0273e-04, -3.4436e-03, 1.8092e-03, -3.8413e-04, 4.3798e-05, -2.5662e-06, 0.0, 0.0),
    4: (-9.932, 4.0479e-03, -2.2256e-03, -2.0304e-03, 1.2826e-03, -2.2126e-04, 1.6254e-05, 0.0, 0.0, 0.0),
    5: (1.5892, -5.411e-03, 5.7995e-03, -2.1272e-03, 5.3359e-04, -7.2779e-05, 3.4186e-06, 1.5286e-06, 0.0, 0.0),
    6: (-3.6743, -2.4707e-02, 9.3509e-03, -2.5808e-03, 9.8048e-05, 1.1959e-04, -1.7655e-05, 0.0, 0.0, 0.0),
    7: (1.6306, -2.4506e-02, 6.8074e-03, -1.4014e-03, -1.5935e-04, 1.6149e-04, -1.7629e-05, 0.0, 0.0, 0.0),
    8: (5.0546, -1.0075e-02, 1.3918e-03, -1.5379e-03, 5.4772e-04, -1.9026e-04, 2.9805e-05, -6.1868e-08, 0.0, 0.0),
    9: (-1.9588, -1.7963e-02, 4.6487e-03, -4.6593e-03, 2.4545e-03, -8.3464e-04, 1.3292e-04, -6.844e-06, 0.0, 0.0),
    10: (-5.7445, -2.2091e-02, -1.581e-02, 1.6525e-02, -1.4873e-02, 7.6071e-03, -2.1298e-03, 3.0823e-04, -1.7884e-05, 0.0),
    11: (8.2475, 1.3463e-02, -4.8855e-02, 3.2377e-02, -1.5867e-02, 5.6437e-03, -1.2341e-03, 1.4365e-04, -6.747e-06, 0.0),
    12: (0.1727, 2.3619e-02, -5.6498e-02, 4.6895e-02, -2.1021e-02, 5.9658e-03, -1.1003e-03, 1.2742e-04, -8.3856e-06, 2.3747e-07),
    13: (9.7603, -1.6144e-02, -2.9166e-02, 3.077e-02, -1.3962e-02, 3.5261e-03, -5.21e-04, 4.4586e-05, -2.0374e-06, 3.8112e-08),
    14: (9.3875, 1.5682e-02, -1.4966e-02, 7.7967e-03, -2.7219e-03, 6.1374e-04, -9.4187e-05, 9.6219e-06, -5.7225e-07, 1.4522e-08),
    15: (9.7757, 1.0177e-02, -1.96e-03, -1.7112e-03, 1.0613e-03, -2.9542e-04, 4.6102e-05, -4.1192e-06, 1.9741e-07, -3.9443e-09),
    16: (-0.63675, -1.115e-02, -6.6244e-04, 3.5976e-04, -6.0877e-05, 3.9294e-06, -2.0509e-08, -8.778e-09, 3.7967e-10, -5.0077e-12),
    17: (-3.0187, 1.4776e-02, -5.7684e-03, 1.3812e-03, -2.1263e-04, 1.9963e-05, -1.1372e-06, 3.8419e-08, -7.0707e-10, 5.4422e-12),
    18: (-9.939, -3.2206e-02, 4.3727e-03, -1.4941e-04, -1.5901e-05, 2.1992e-06, -1.2603e-07, 4.0496e-09, -7.1103e-11, 5.3126e-13),
    19: (-0.8515, -3.288e-02, 5.7796e-03, -7.8871e-04, 7.8468e-05, -5.4092e-06, 2.4522e-07, -6.9224e-09, 1.1001e-10, -7.5007e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11914107B2/embodiment-3")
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
