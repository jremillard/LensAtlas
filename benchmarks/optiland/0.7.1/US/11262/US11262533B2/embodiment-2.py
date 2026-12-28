"""US11262533B2/embodiment-2: miniature camera lens, 6 elements, 3.728 mm, f/1.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.728 / 1.69
HALF_FIELD = 39.325

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.412, None),  # 1: stop
    (1.631, 0.554, (1.5467, 55.82)),
    (2.871, 0.102, None),
    (3.925, 0.23, (1.6686, 20.53)),
    (3.372, 0.252, None),  # 5
    (5.838, 0.476, (1.5467, 55.82)),
    (-10.766, 0.21, None),
    (-8.896, 0.445, (1.6422, 23.83)),
    (42.741, 0.244, None),
    (8.013, 0.717, (1.5467, 55.82)),  # 10
    (-1.272, 0.259, None),
    (-2.953, 0.3, (1.5375, 56.12)),
    (1.324, 0.47, None),
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 0.4, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.21448, 1.441e-02, -7.4418e-02, 4.2933e-01, -1.3732e+00, 2.6997e+00, -3.3055e+00, 2.4506e+00, -1.0066e+00, 1.7479e-01),
    3: (-3.3785, -5.5944e-02, 2.0023e-02, 9.8743e-03, -3.7832e-01, 1.2342e+00, -2.163e+00, 2.184e+00, -1.1793e+00, 2.6468e-01),
    4: (4.2494, -1.6387e-01, 6.9893e-02, 5.5798e-03, -2.6472e-01, 1.0227e+00, -1.9613e+00, 2.1177e+00, -1.2169e+00, 2.9167e-01),
    5: (5.4258, -1.3007e-01, 6.116e-02, 7.8908e-02, -4.0679e-01, 1.305e+00, -2.4612e+00, 2.7304e+00, -1.6444e+00, 4.1272e-01),
    6: (-81.704, -3.4722e-02, -7.0944e-02, -1.7049e-01, 8.7203e-01, -2.7053e+00, 4.9227e+00, -5.4747e+00, 3.4242e+00, -9.3173e-01),
    7: (83.343, -1.3275e-01, -5.0672e-02, 7.9625e-02, -4.2062e-01, 9.3992e-01, -1.0811e+00, 6.9476e-01, -2.3525e-01, 2.9289e-02),
    8: (29.208, -1.9093e-01, 1.3205e-01, -4.3285e-01, 1.1763e+00, -2.156e+00, 2.7987e+00, -2.2474e+00, 9.7339e-01, -1.7454e-01),
    9: (-99.0, -1.6843e-01, 1.3508e-01, -1.6599e-01, 2.3805e-01, -2.2363e-01, 1.3455e-01, -4.9911e-02, 1.017e-02, -8.4888e-04),
    10: (19.519, -7.6545e-02, 6.428e-02, -1.4685e-01, 2.5614e-01, -2.576e-01, 1.5473e-01, -5.6668e-02, 1.163e-02, -1.0107e-03),
    11: (-7.9598, -1.2617e-01, 2.0886e-01, -2.8516e-01, 2.7206e-01, -1.4998e-01, 4.5157e-02, -6.7439e-03, 3.2819e-04, 1.2669e-05),
    12: (-1.9376, -1.2907e-01, -4.5694e-02, 1.6311e-01, -1.4811e-01, 7.7092e-02, -2.4256e-02, 4.5172e-03, -4.586e-04, 1.9605e-05),
    13: (-7.5625, -1.4607e-01, 1.1449e-01, -6.678e-02, 2.7866e-02, -8.2283e-03, 1.6532e-03, -2.1306e-04, 1.5759e-05, -5.0426e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11262533B2/embodiment-2")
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
