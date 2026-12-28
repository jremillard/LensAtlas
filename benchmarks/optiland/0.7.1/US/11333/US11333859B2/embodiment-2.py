"""US11333859B2/embodiment-2: miniature camera lens, 6 elements, 3.615 mm, f/1.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.615 / 1.87
HALF_FIELD = 38.64

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.286, None),  # 1: stop
    (1.665, 0.593, (1.5457, 55.95)),
    (1.64, 0.07, None),
    (1.52, 0.181, (1.6672, 20.41)),
    (1.443, 0.264, None),  # 5
    (3.638, 0.383, (1.5457, 55.95)),
    (3.502, 0.037, None),
    (2.891, 0.395, (1.5456, 56.03)),
    (-53.755, 0.477, None),
    (2.909, 0.519, (1.5457, 55.95)),  # 10
    (-12.934, 0.774, None),
    (7.45, 0.212, (1.5456, 56.03)),
    (1.573, 0.35, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.321, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.61421, -3.5291e-02, 4.0048e-02, -1.5196e-01, 2.9569e-01, -3.2096e-01, 1.73e-01, -3.4182e-02),
    3: (-15.103, -8.9101e-02, 2.2141e-01, -3.196e-01, 3.9073e-01, -2.2912e-01, -2.3483e-02, 1.0125e-01),
    4: (-4.2101, -4.2649e-01, 5.3402e-01, -2.8026e-01, -1.0876e-02, 5.727e-02, -1.4803e-01, 1.2368e-01),
    5: (-1.09, -2.0788e-01, 3.0359e-01, -4.7683e-01, 1.284e+00, -2.3948e+00, 2.0759e+00, -7.929e-01),
    6: (8.7208, -4.0526e-02, -4.3061e-02, 1.234e-01, -8.3619e-01, 1.5958e+00, -1.3534e+00, 3.7956e-01),
    7: (-59.058, -3.5267e-01, -1.2819e-01, 1.4727e+00, -2.7531e+00, 2.4457e+00, -1.1026e+00, 2.8921e-01),
    8: (2.9339, -6.6182e-01, 4.2736e-01, 1.3402e-01, 4.5316e-01, -1.7926e+00, 1.7116e+00, -5.2392e-01),
    9: (2249.1, -2.6506e-01, 5.6787e-02, 3.0387e-01, -4.1079e-01, 2.0851e-01, -5.1792e-02, -2.7809e-03),
    10: (-34.879, -1.4474e-02, -1.5093e-01, -5.9769e-02, 3.4552e-01, -3.2953e-01, 1.3733e-01, -2.2915e-02),
    11: (-359.23, -6.8635e-02, -1.3982e-02, -8.8883e-02, 1.496e-01, -7.8317e-02, 1.711e-02, -1.2205e-03),
    12: (-3376.8, -3.0062e-01, 1.3095e-01, 2.1038e-03, -1.5105e-02, 4.2516e-03, -4.4576e-04, 1.207e-05),
    13: (-10.56, -1.6046e-01, 1.1953e-01, -5.1514e-02, 1.4225e-02, -2.4703e-03, 2.4475e-04, -1.046e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11333859B2/embodiment-2")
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
