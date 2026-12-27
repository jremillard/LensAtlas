"""US10678021B2/example-2: miniature camera lens, 6 elements, 5.55 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.55 / 1.85
HALF_FIELD = 38.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.74, None),  # 1: stop
    (1.8572, 0.9359, (1.544, 55.86)),
    (11.3404, 0.0734, None),
    (14.5777, 0.272, (1.661, 20.37)),
    (4.2204, 0.5225, None),  # 5
    (39.0415, 0.3116, (1.661, 20.37)),
    (32.9021, 0.197, None),
    (-6.3976, 0.6783, (1.535, 55.66)),
    (-3.6048, 0.6462, None),
    (12.0963, 0.5529, (1.661, 20.37)),  # 10
    (-216.4456, 0.258, None),
    (87.1604, 0.501, (1.535, 55.66)),
    (2.406, 0.2065, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.8163, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -6.342804e-04, 5.655337e-03, -4.022756e-03, 1.82166e-03, -2.846371e-04, 6.266105e-05, -1.876379e-05, 0.0, 0.0),
    3: (0.0, 2.234428e-02, -8.53842e-02, 1.555427e-01, -1.504253e-01, 8.180085e-02, -2.341677e-02, 2.741503e-03, 0.0, 0.0),
    4: (0.0, 2.306549e-02, -5.177875e-02, 1.003881e-01, -9.44574e-02, 4.971829e-02, -1.335419e-02, 1.45051e-03, 0.0, 0.0),
    5: (0.0, 2.963554e-02, -4.176486e-03, 2.612834e-02, -3.889139e-02, 6.084507e-02, -4.914423e-02, 1.649142e-02, 0.0, 0.0),
    6: (0.0, -4.669113e-02, -7.192142e-02, 8.530819e-02, -4.179403e-02, -3.349007e-02, 4.412678e-02, -1.227326e-02, 0.0, 0.0),
    7: (0.0, -4.093846e-02, -7.578732e-02, 8.769303e-02, -5.498314e-02, 1.81501e-02, -1.807224e-04, -7.805473e-04, 0.0, 0.0),
    8: (0.0, -1.82826e-02, -9.335539e-03, -3.486233e-02, 9.957474e-02, -8.176753e-02, 3.352026e-02, -7.581506e-03, 9.076717e-04, -4.508993e-05),
    9: (-4.7, -4.687316e-02, 2.167643e-02, -2.858853e-02, 3.852318e-02, -2.225627e-02, 6.689786e-03, -1.116383e-03, 9.860436e-05, -3.609409e-06),
    10: (0.0, -6.569252e-03, -4.70318e-02, 1.882355e-02, -1.137796e-03, -7.060111e-04, 1.442286e-05, 5.237772e-05, -9.490414e-06, 5.011811e-07),
    11: (0.0, 5.39808e-02, -7.841651e-02, 3.503142e-02, -8.494981e-03, 1.260978e-03, -1.309689e-04, 1.114399e-05, -7.225287e-07, 2.301853e-08),
    12: (0.0, -8.474884e-02, 2.141104e-02, -2.663913e-03, 1.937787e-04, -7.590533e-06, 6.645372e-08, 5.47112e-09, -1.113657e-10, -1.480635e-12),
    13: (-12.40285, -6.36519e-02, 1.959963e-02, -2.894987e-03, -6.218703e-05, 8.797136e-05, -1.376079e-05, 1.038188e-06, -3.974873e-08, 6.182129e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10678021B2/example-2")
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
