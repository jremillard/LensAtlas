"""US10802247B2/embodiment-2: miniature camera lens, 6 elements, 3.978 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.978 / 2
HALF_FIELD = 41.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.229, None),  # 1: stop
    (1.998, 0.276, (1.6522, 56.3)),
    (2.205, 0.165, None),
    (2.479, 0.545, (1.514, 56.8)),
    (9.164, 0.304, None),  # 5
    (312.601, 0.22, (1.6674, 24.51)),
    (-67.813, 0.179, None),
    (-3.091, 0.644, (1.7057, 70)),
    (-1.627, 0.094, None),
    (-1.318, 0.263, (1.614, 25.6)),  # 10
    (-2.622, 0.444, None),
    (1.331, 0.795, (1.5012, 47.28)),
    (1.180775, 0.69, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.675, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.38637, -1.4016349e-02, 6.294726e-03, -1.3290761e-02, 1.3514176e-02, -9.234984e-03, 3.353244e-03, -1.121559e-03),
    3: (-0.013939, -1.8676327e-02, -6.696302e-03, 5.072229e-03, -9.13201e-04, -9.86086e-03, 5.289874e-03, -2.781235e-03),
    4: (-9.1499, 4.2497284e-02, -4.4962546e-02, -9.645415e-03, 3.7994351e-02, -6.1767924e-02, 2.9596692e-02, -1.040607e-02),
    5: (38.368, -5.0220368e-02, -3.6039745e-02, -3.758921e-02, 4.9628928e-02, -6.2078072e-02, 2.5288162e-02, -4.14658e-04),
    6: (0.0, -8.9732171e-02, -4.548699e-02, -5.0793971e-02, -4.49176e-03, 2.6635055e-02, 3.194459e-03, -2.457295e-03),
    7: (2426.3, -6.0224051e-02, 4.7541963e-02, -1.4056245e-01, 1.5067355e-01, -8.722983e-02, 2.025426e-02, 1.13596e-04),
    8: (3.9731, -2.1275277e-02, 3.5725422e-02, 6.4185478e-02, -5.9443295e-02, -1.2676979e-02, 2.171556e-02, -4.138065e-03),
    9: (-0.25834, 5.863801e-03, -3.4874266e-02, 5.6116904e-02, -3.7491524e-02, 1.5524972e-02, -2.838244e-03, 2.35165e-05),
    10: (-2.5984, 7.321717e-03, -1.8383017e-01, 3.6669658e-01, -4.3443116e-01, 3.0403895e-01, -1.1054029e-01, 1.5832062e-02),
    11: (-1.7809, -1.5386641e-01, 2.4462998e-01, -2.5679451e-01, 1.7092216e-01, -6.3895241e-02, 1.24e-02, -9.56e-04),
    12: (-5.9464, -1.5386641e-01, 2.5982496e-02, -1.981475e-03, -2.19055e-04, 1.7e-05, 7.11e-06, -7.12e-07),
    13: (-3.6338, -1.1214598e-01, 1.6536535e-02, -2.863353e-03, 3.01347e-04, -1.79e-05, 4.1e-07, 2.52e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10802247B2/embodiment-2")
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
