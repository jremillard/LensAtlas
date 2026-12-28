"""US10409035B2/embodiment-2: miniature camera lens, 6 elements, 4.409 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.409 / 2.2
HALF_FIELD = 41.395

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2, None),  # 1: stop
    (1.95, 0.466, (1.7335, 51.78)),
    (6.691, 0.044, None),
    (6.894, 0.261, (1.6448, 22.44)),
    (3.165, 0.394, None),  # 5
    (-17.927, 0.703, (1.5439, 55.95)),
    (-4.892, 0.279, None),
    (-4.087, 0.336, (1.6355, 23.97)),
    (-11.692, 0.358, None),
    (3.317, 0.555, (1.5352, 56.12)),  # 10
    (-10.067, 0.826, None),
    (-1.433, 0.281, (1.5352, 56.12)),
    (-8.468, 0.35, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.14, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.41804, 3.5055e-03, -4.6455e-03, -1.7772e-02, 1.096e-03, -9.7631e-03, 4.4581e-03, -7.4405e-03),
    3: (15.527, -1.2763e-01, 9.0512e-02, -3.587e-02, -3.4786e-02, 7.513e-03, 4.9963e-03, -3.4762e-03),
    4: (31.245, -1.5507e-01, 1.9027e-01, -5.5271e-02, -2.6637e-02, 5.6099e-03, 9.6199e-03, -4.3435e-03),
    5: (5.5017, -3.272e-02, 7.0787e-02, -2.7417e-02, 2.0866e-02, -3.1751e-02, 4.2477e-02, -2.2392e-02),
    6: (0.0, -6.641e-02, -1.4168e-02, -1.4785e-02, -1.2338e-02, 3.3904e-02, -1.9102e-02, 1.8404e-02),
    7: (-25.718, -7.1173e-02, -1.8153e-02, 9.7723e-03, 6.3438e-03, -1.2885e-02, 9.4587e-03, -1.1247e-03),
    8: (-35.937, -1.2896e-01, 7.1614e-02, -1.3646e-02, -2.3199e-04, 2.5001e-03, -1.2934e-03, 1.0188e-04),
    9: (-34.096, -1.2043e-01, 5.9733e-02, -1.2778e-03, -2.1427e-03, -3.228e-04, 1.1442e-04, -1.0245e-06),
    10: (-3.1568, -6.4667e-02, 2.6055e-03, 2.0032e-04, -9.6768e-04, 5.8193e-04, -1.9373e-04, 2.0428e-05),
    11: (0.0, 3.0285e-02, -3.0283e-02, 9.0845e-03, -1.5811e-03, 1.6808e-04, -1.699e-05, 1.0279e-06),
    12: (-1.7111, 2.2052e-02, -1.5704e-02, 5.8172e-03, -9.9031e-04, 8.9642e-05, -4.2317e-06, 8.3872e-08),
    13: (-16.176, 4.5377e-03, -8.3323e-03, 2.6498e-03, -5.1181e-04, 5.2723e-05, -2.6552e-06, 5.9651e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10409035B2/embodiment-2")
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
