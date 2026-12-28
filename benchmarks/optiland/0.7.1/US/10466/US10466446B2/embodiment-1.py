"""US10466446B2/embodiment-1: miniature camera lens, 6 elements, 4.133 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.133 / 2.2
HALF_FIELD = 43.145

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.14, None),  # 1: stop
    (2.048, 0.465, (1.5449, 55.93)),
    (7.702, 0.04, None),
    (6.349, 0.215, (1.6613, 20.37)),
    (4.929, 0.386, None),  # 5
    (-4.139, 0.21, (1.6713, 19.24)),
    (-11.925, 0.113, None),
    (4.677, 0.34, (1.7292, 54.68)),
    (13.797, 0.75, None),
    (11.654, 0.709, (1.5352, 56.09)),  # 10
    (-2.263, 0.878, None),
    (-1.739, 0.25, (1.5352, 56.09)),
    (6.835, 0.135, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 1.8745e-03, -6.642e-03, -2.1287e-03, -2.1129e-03, -1.2947e-02, 1.886e-03, 0.0),
    3: (0.0, -4.2551e-02, -8.4827e-03, 1.9384e-03, -1.7359e-02, -1.5904e-03, 2.099e-03, 3.7697e-03),
    4: (-34.74, -3.0228e-02, 2.426e-03, 1.7691e-02, 1.1601e-02, -2.2991e-03, -2.7639e-03, 1.8973e-03),
    5: (0.0, -2.3657e-02, 7.9115e-04, 2.0405e-02, 6.4607e-03, 7.2663e-03, 4.097e-03, -4.2687e-03),
    6: (11.323, -1.4236e-02, -4.3103e-03, -1.2029e-03, 8.1826e-03, 5.9851e-03, 4.451e-03, 3.2157e-03),
    7: (87.855, -4.8912e-02, 4.0996e-02, 5.0752e-03, -1.0189e-02, 6.4013e-03, -3.7014e-03, 1.7491e-03),
    8: (0.0, -1.0239e-01, 4.2579e-02, -1.9874e-03, -9.4859e-04, 1.3813e-04, 4.733e-05, -1.6139e-05),
    9: (0.0, -6.9627e-02, 9.4496e-03, -5.3983e-04, 3.3284e-03, -3.1271e-04, 1.5593e-04, -4.8282e-05),
    10: (28.024, -2.5392e-02, 5.6462e-03, -3.2694e-03, 2.5422e-04, -2.7858e-06, 2.2097e-06, 8.2806e-07),
    11: (-0.31859, 2.0383e-02, 5.0824e-03, -1.7556e-03, 2.7052e-04, -4.8455e-06, -9.823e-07, -1.3313e-07),
    12: (-2.9053, -4.2255e-02, 7.718e-03, 1.1457e-04, -6.3269e-05, -5.757e-06, 1.2919e-06, -5.0685e-08),
    13: (3.6554, -3.06e-02, 3.1883e-03, -2.2439e-04, 5.6163e-06, -4.8262e-06, 8.2119e-07, -4.1125e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10466446B2/embodiment-1")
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
