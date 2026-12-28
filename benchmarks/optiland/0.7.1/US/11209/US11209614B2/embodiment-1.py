"""US11209614B2/embodiment-1: miniature camera lens, 6 elements, 5.041 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.041 / 1.75
HALF_FIELD = 37.995

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.412, None),  # 1: stop
    (2.613, 1.025, (1.5444, 55.82)),
    (10.663, 0.109, None),
    (2.908, 0.25, (1.6701, 19.39)),
    (2.447, 0.525, None),  # 5
    (-11.25, 0.76, (1.5444, 55.82)),
    (-4.573, 0.279, None),
    (-37.555, 0.39, (1.6449, 22.54)),
    (17.925, 0.456, None),
    (11.807, 0.694, (1.5444, 55.82)),  # 10
    (-2.418, 0.475, None),
    (-6.397, 0.622, (1.5444, 55.82)),
    (2.054, 0.547, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.259, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.030173, 8.9632e-04, 1.0893e-03, -9.154e-04, 4.7441e-04, -5.3695e-05, -6.5035e-05, 3.3495e-05, -6.8371e-06, 3.2735e-07),
    3: (42.753, -3.6385e-02, 2.5303e-02, -5.2723e-03, -2.2305e-02, 3.9681e-02, -3.6563e-02, 1.9699e-02, -5.8275e-03, 7.2687e-04),
    4: (-11.335, -1.6426e-02, 5.8873e-03, -9.5863e-04, -4.833e-04, 4.4138e-04, -2.3812e-04, 6.553e-05, -1.5785e-05, -9.4377e-07),
    5: (-4.1129, -1.4164e-02, 4.4589e-03, 1.5246e-03, -3.9956e-03, 3.489e-03, -1.8973e-03, 6.2085e-04, -1.1575e-04, 9.303e-06),
    6: (-119.66, -3.6711e-02, -4.7337e-03, 3.1672e-02, -1.4677e-01, 2.8561e-01, -3.205e-01, 2.1023e-01, -7.5114e-02, 1.1303e-02),
    7: (-0.33911, -4.8133e-02, 1.0083e-03, 2.9307e-02, -8.2405e-02, 1.0222e-01, -7.4593e-02, 3.272e-02, -7.9601e-03, 8.2314e-04),
    8: (-199.99, -8.3109e-02, 2.8788e-02, -2.3051e-02, 2.4424e-02, -2.4246e-02, 1.5369e-02, -5.2999e-03, 9.1482e-04, -6.2764e-05),
    9: (-200.0, -6.3799e-02, 1.2268e-02, -4.186e-03, 4.1577e-03, -3.93e-03, 2.1563e-03, -6.0556e-04, 8.1941e-05, -4.2152e-06),
    10: (-200.0, 1.9131e-02, -2.1349e-02, 7.4215e-03, 3.628e-04, -1.4516e-03, 6.1124e-04, -1.2808e-04, 1.3717e-05, -5.879e-07),
    11: (-2.8253, 4.3118e-02, -2.005e-02, 2.6666e-03, 2.6874e-03, -1.4097e-03, 2.9409e-04, -3.1104e-05, 1.6291e-06, -3.2728e-08),
    12: (0.78203, -4.7293e-02, 2.21e-03, 4.4686e-03, -1.3082e-03, 1.8199e-04, -1.4774e-05, 7.1679e-07, -1.9339e-08, 2.2381e-10),
    13: (-6.1117, -4.0236e-02, 1.2264e-02, -2.741e-03, 4.238e-04, -4.3756e-05, 2.7751e-06, -9.6169e-08, 1.4221e-09, -1.7795e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11209614B2/embodiment-1")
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
