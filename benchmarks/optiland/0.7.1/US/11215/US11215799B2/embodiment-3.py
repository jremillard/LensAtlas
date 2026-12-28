"""US11215799B2/embodiment-3: miniature camera lens, 6 elements, 3.849 mm, f/2.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.849 / 2.02
HALF_FIELD = 40.065

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.08, None),  # 1: stop
    (1.779, 0.27, (1.5449, 55.93)),
    (2.327, 0.1, None),
    (3.46, 0.631, (1.5449, 55.93)),
    (-4.523, 0.03, None),  # 5
    (3.532, 0.225, (1.6713, 19.24)),
    (1.812, 0.496, None),
    (19.46, 0.371, (1.651, 21.51)),
    (6.228, 0.324, None),
    (5.979, 0.657, (1.5449, 55.93)),  # 10
    (-1.267, 0.237, None),
    (-2.685, 0.516, (1.5449, 55.93)),
    (1.651, 0.732, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.1923, 6.7835e-03, -3.005e-02, -8.1239e-03, -2.0509e-02, -1.2662e-02, 2.7719e-02, -1.0047e-02),
    3: (-0.21703, 1.0615e-02, -2.4331e-02, -4.504e-02, -9.8721e-03, 1.3424e-02, 1.015e-02, -5.4652e-03),
    4: (1.5349, 2.0613e-02, 3.6699e-04, -1.3548e-02, 1.2436e-03, 6.6764e-03, 3.4811e-03, -3.9485e-03),
    5: (-82.269, -5.196e-02, -1.484e-03, 1.2431e-02, -4.0601e-03, 2.2105e-03, -1.5351e-03, -7.7345e-04),
    6: (0.0, -6.6051e-02, -6.5868e-03, 4.6441e-03, 1.7644e-04, 7.6556e-04, 5.6333e-03, -3.4179e-03),
    7: (-8.1289, 3.9341e-02, -3.3148e-03, -1.9964e-02, 1.5847e-02, 1.1296e-02, -1.2639e-02, 4.8325e-03),
    8: (0.0, -1.3193e-01, 5.3123e-02, 6.79e-03, -1.8193e-02, -2.6708e-04, 1.007e-02, -5.0243e-03),
    9: (0.0, -1.8892e-01, 6.9823e-02, -1.6209e-02, 3.8802e-04, 2.2584e-03, 4.0085e-04, -4.3419e-04),
    10: (0.0, -8.7181e-02, 1.7853e-04, 3.9033e-03, 1.105e-04, -1.5847e-05, 2.2134e-05, -1.489e-05),
    11: (-4.4305, -2.4487e-02, 1.4592e-02, -6.612e-04, -2.1098e-04, -3.2817e-05, 1.4206e-06, 6.9072e-07),
    12: (0.0, 7.7388e-03, 4.0493e-03, 1.8904e-04, -2.9478e-05, -8.1093e-06, -8.7097e-07, 2.7021e-07),
    13: (-10.895, -2.72e-02, 4.1548e-03, -5.3713e-04, 2.0745e-05, 9.2638e-07, -2.1197e-07, 1.4942e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11215799B2/embodiment-3")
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
