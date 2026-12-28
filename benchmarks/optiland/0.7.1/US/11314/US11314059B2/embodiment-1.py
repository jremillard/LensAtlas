"""US11314059B2/embodiment-1: miniature camera lens, 7 elements, 4.848 mm, f/1.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.848 / 1.55
HALF_FIELD = 38.995

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.52, None),  # 1: stop
    (2.428, 0.787, (1.7154, 53.87)),
    (3.898, 0.039, None),
    (3.157, 0.317, (2.1157, 17.02)),
    (2.992, 0.573, None),  # 5
    (21.196, 0.324, (1.6667, 20.53)),
    (8.143, 0.067, None),
    (25.963, 0.728, (1.5462, 55.82)),
    (-7.483, 0.325, None),
    (5.317, 0.328, (1.6407, 23.82)),  # 10
    (3.034, 0.1, None),
    (2.562, 0.419, (1.5462, 55.82)),
    (14.768, 0.2, None),
    (3.335, 0.819, (1.5363, 55.69)),
    (1.708, 0.535, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.489, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.65252, -5.2061e-03, -3.3032e-03, -6.0404e-04, 1.0283e-03, -7.1648e-04, 1.9145e-04, -2.8388e-05),
    3: (-39.936, -3.208e-02, 3.6713e-02, -1.9447e-02, 5.4669e-03, -1.3494e-03, 4.0459e-04, -6.6115e-05),
    4: (2.2356, -7.2573e-02, 5.76e-02, -3.2488e-02, 1.1885e-02, -4.3069e-03, 1.3603e-03, -1.7778e-04),
    5: (3.8455, -3.5469e-03, -3.2757e-02, 6.9403e-02, -9.8536e-02, 7.5138e-02, -3.1265e-02, 5.2322e-03),
    6: (255.34, -6.9241e-02, 6.6726e-02, -1.6015e-01, 1.7825e-01, -1.1686e-01, 3.8458e-02, -4.1626e-03),
    7: (-184.23, -5.9523e-02, 1.0296e-01, -1.9719e-01, 1.8147e-01, -9.9538e-02, 3.188e-02, -4.2899e-03),
    8: (-37.657, -5.9902e-02, 9.3536e-02, -1.1315e-01, 6.7521e-02, -1.8768e-02, 2.2719e-03, -8.0177e-05),
    9: (8.7194, -6.5215e-02, 3.9119e-02, -3.0521e-02, 1.1228e-02, 6.0362e-04, -1.5658e-03, 3.0329e-04),
    10: (-292.42, -1.6322e-02, -1.2811e-02, 3.9215e-02, -4.2069e-02, 1.8804e-02, -3.914e-03, 3.1575e-04),
    11: (-51.553, -1.0717e-01, 5.5084e-02, 1.5203e-02, -3.2545e-02, 1.4381e-02, -2.6899e-03, 1.8696e-04),
    12: (-11.159, 2.1657e-02, -1.0535e-01, 9.027e-02, -4.1271e-02, 9.8107e-03, -1.1588e-03, 5.5101e-05),
    13: (-297.44, 7.999e-02, -1.2748e-01, 7.5812e-02, -2.5284e-02, 4.7347e-03, -4.5798e-04, 1.7777e-05),
    14: (-40.441, -1.4822e-01, 4.7241e-02, -5.0289e-03, -1.8115e-04, 8.7e-05, -7.0428e-06, 1.8305e-07),
    15: (-5.9223, -8.4923e-02, 3.4835e-02, -8.3018e-03, 1.1666e-03, -9.6559e-05, 4.4009e-06, -8.6169e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11314059B2/embodiment-1")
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
