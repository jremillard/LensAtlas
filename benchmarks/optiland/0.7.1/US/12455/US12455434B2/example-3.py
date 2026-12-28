"""US12455434B2/example-3: miniature camera lens, 8 elements, 7.427 mm, f/2.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.427 / 2.19
HALF_FIELD = 38.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.25, None),  # 1: stop
    (2.68, 0.732, (1.544, 56.44)),
    (7.841, 0.058, None),
    (3.9, 0.324, (1.671, 19.24)),
    (2.792, 0.13, None),  # 5
    (6.036, 0.691, (1.544, 56.44)),
    (47.785, 0.647, None),
    (-60.951, 0.3, (1.544, 56.44)),
    (46.723, 0.418, None),
    (-10.711, 0.53, (1.671, 19.24)),  # 10
    (-10.167, 0.354, None),
    (-5.838, 0.431, (1.567, 37.4)),
    (-12.054, 0.03, None),
    (7.451, 0.576, (1.535, 55.69)),
    (6.441, 0.119, None),  # 15
    (2.509, 0.837, (1.535, 55.69)),
    (2.163, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 1.393, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.8030111, 2.599278e-03, 4.760341e-03, -1.106083e-04, -6.513624e-03, 8.255943e-03, -4.948968e-03, 1.612597e-03, -2.737177e-04, 1.864203e-05),
    3: (0.0, -2.236793e-02, 4.620835e-02, -3.556406e-02, 8.880695e-03, 8.249023e-03, -8.514119e-03, 3.501398e-03, -7.278063e-04, 6.192242e-05),
    4: (-1.170305, -4.534383e-02, 5.209272e-02, -4.239653e-02, 1.405426e-02, 6.573312e-03, -8.382103e-03, 3.498811e-03, -7.032897e-04, 5.666797e-05),
    5: (-3.506672, -4.997563e-03, 1.600435e-02, -3.359356e-02, 5.841757e-02, -6.361557e-02, 4.274843e-02, -1.698982e-02, 3.633341e-03, -3.218069e-04),
    6: (0.0, 2.166115e-02, -1.646671e-02, 3.066189e-02, -2.186801e-02, 3.284167e-03, 6.560691e-03, -4.804733e-03, 1.311481e-03, -1.290837e-04),
    7: (0.0, -4.270251e-03, 2.876159e-02, -5.745723e-02, 7.220837e-02, -5.142352e-02, 1.908585e-02, -2.152158e-03, -6.572623e-04, 1.630877e-04),
    8: (0.0, -4.394859e-02, 2.272344e-03, -1.195528e-02, 1.450174e-02, -9.405036e-03, 1.162871e-03, 2.095889e-03, -1.170797e-03, 1.893579e-04),
    9: (0.0, -5.341124e-02, 1.150191e-02, -8.404802e-03, -6.807246e-03, 1.900504e-02, -1.667232e-02, 7.500984e-03, -1.742991e-03, 1.660678e-04),
    10: (0.0, -7.073947e-02, 4.223377e-02, -1.858972e-02, -9.875866e-04, 7.013623e-03, -4.004198e-03, 1.006813e-03, -1.032361e-04, 1.014988e-06),
    11: (0.0, -6.92786e-02, 4.944741e-02, -2.654818e-02, 4.944461e-03, 3.375968e-03, -2.486411e-03, 6.956121e-04, -9.304121e-05, 4.907423e-06),
    12: (-11.32967, 2.600643e-02, 1.029657e-03, -1.356755e-02, 7.939523e-03, -2.658792e-03, 5.718576e-04, -8.096976e-05, 6.709433e-06, -2.675434e-07),
    13: (-35.12271, 1.120497e-03, 1.608445e-02, -1.001073e-02, 2.418054e-03, -2.284645e-04, -1.643004e-05, 6.110545e-06, -5.526653e-07, 1.762091e-08),
    14: (-1.295753, -2.451333e-02, 1.010169e-02, -6.599748e-03, 2.218825e-03, -4.584928e-04, 5.899269e-05, -4.487428e-06, 1.835576e-07, -3.151221e-09),
    15: (0.03064777, -2.222579e-03, -2.130268e-03, -1.548673e-03, 7.33446e-04, -1.54435e-04, 1.81336e-05, -1.209161e-06, 4.266243e-08, -6.202198e-10),
    16: (-1.221343, -1.025689e-01, 3.079078e-02, -7.60343e-03, 1.256657e-03, -1.310143e-04, 8.551111e-06, -3.398214e-07, 7.546501e-09, -7.224319e-11),
    17: (-4.888969, -5.070537e-02, 1.284881e-02, -2.667916e-03, 3.70701e-04, -3.272499e-05, 1.818621e-06, -6.209336e-08, 1.19648e-09, -9.894041e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12455434B2/example-3")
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
