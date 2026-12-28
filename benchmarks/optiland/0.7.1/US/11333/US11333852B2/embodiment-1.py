"""US11333852B2/embodiment-1: miniature camera lens, 6 elements, 4.447 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.447 / 1.75
HALF_FIELD = 41.58

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.353, None),  # 1: stop
    (2.268, 0.828, (1.5467, 55.82)),
    (5.22, 0.225, None),
    (4.355, 0.217, (1.6781, 19.39)),
    (4.057, 0.36, None),  # 5
    (-18.448, 0.554, (1.5467, 55.82)),
    (-1.524, 0.168, None),
    (-1.752, 0.21, (1.6516, 22.54)),
    (-35.926, 0.42, None),
    (2.729, 0.782, (1.6464, 23.54)),  # 10
    (26.34, 0.769, None),
    (-5.698, 0.429, (1.5467, 55.82)),
    (3.07, 0.338, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.179, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.23254, 4.3088e-03, 1.5249e-02, -5.2745e-02, 7.4746e-02, -5.9004e-02, 2.8889e-02, -8.9192e-03, 1.4601e-03, -6.9297e-05),
    3: (-5.8923, -4.9165e-02, 7.8649e-02, -1.9623e-01, 3.3992e-01, -3.8297e-01, 2.6709e-01, -1.1299e-01, 2.6884e-02, -2.7436e-03),
    4: (7.1268, -1.4644e-01, 9.6338e-02, -3.3132e-01, 7.7112e-01, -1.1073e+00, 9.7921e-01, -5.2445e-01, 1.5758e-01, -2.0343e-02),
    5: (8.7729, -1.0986e-01, 5.233e-02, -2.7235e-01, 7.615e-01, -1.2199e+00, 1.1535e+00, -6.3976e-01, 1.906e-01, -2.3187e-02),
    6: (168.65, -4.7136e-02, -1.3175e-02, 2.8754e-01, -9.785e-01, 1.7753e+00, -1.9817e+00, 1.3327e+00, -4.9862e-01, 7.9979e-02),
    7: (-9.511, -1.2806e-01, 1.6606e-01, -6.1344e-02, -3.2494e-01, 7.0701e-01, -7.0961e-01, 3.9195e-01, -1.1556e-01, 1.4327e-02),
    8: (-14.995, -1.0068e-01, 1.8147e-01, -2.0916e-01, 1.7738e-01, -1.1881e-01, 6.3253e-02, -2.3814e-02, 5.3784e-03, -5.4561e-04),
    9: (-89.477, -8.6869e-02, 3.6172e-02, 2.088e-02, -4.642e-02, 3.4055e-02, -1.2379e-02, 2.2965e-03, -1.8511e-04, 1.5856e-06),
    10: (-20.248, 3.4508e-02, -8.5646e-02, 8.595e-02, -6.1697e-02, 2.829e-02, -8.1855e-03, 1.4275e-03, -1.3586e-04, 5.2167e-06),
    11: (14.936, 3.5308e-02, -5.3426e-02, 4.1148e-02, -2.2916e-02, 8.4302e-03, -1.9869e-03, 2.8868e-04, -2.359e-05, 8.3103e-07),
    12: (0.97364, -1.0351e-01, 3.2111e-02, -6.6847e-03, 2.0697e-03, -5.5676e-04, 8.9562e-05, -8.1364e-06, 3.9131e-07, -7.8496e-09),
    13: (-13.143, -7.3737e-02, 2.8133e-02, -9.3018e-03, 2.3311e-03, -4.0709e-04, 4.6799e-05, -3.3369e-06, 1.3273e-07, -2.233e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11333852B2/embodiment-1")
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
