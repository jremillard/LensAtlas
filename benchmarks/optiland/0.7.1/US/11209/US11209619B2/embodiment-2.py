"""US11209619B2/embodiment-2: miniature camera lens, 3 elements, 2.271 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.271 / 2.2
HALF_FIELD = 38.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.06, None),  # 1: stop
    (1.194, 0.454, (1.5446, 56.04)),
    (45.638, 0.301, None),
    (-0.862, 0.179, (1.6614, 20.41)),
    (-1.231, 0.401, None),  # 5
    (1.041, 0.58, (1.5352, 56.12)),
    (1.272, 0.606, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.176, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-32.659, 2.0112e+00, -1.6453e+01, 1.1427e+02, -5.9054e+02, 1.9429e+03, -3.6362e+03, 2.9379e+03),
    3: (-997.58, -1.0517e+00, 1.1436e+01, -1.5109e+02, 1.1634e+03, -5.2836e+03, 1.2943e+04, -1.3001e+04),
    4: (0.40639, -1.9336e+00, 2.104e+01, -2.1873e+02, 1.7359e+03, -7.5581e+03, 1.7233e+04, -1.6263e+04),
    5: (-0.37765, -1.1947e+00, 2.017e+00, 2.7373e+01, -1.6681e+02, 5.5161e+02, -8.869e+02, 4.9788e+02),
    6: (-6.8258, -1.7452e-01, -1.4712e-01, 4.3071e-01, -3.4375e-01, 1.0324e-01, -1.0289e-03, -3.2882e-03),
    7: (-0.86872, -3.5402e-01, 5.7117e-02, 1.8954e-01, -2.6466e-01, 1.6292e-01, -4.9783e-02, 5.9886e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11209619B2/embodiment-2")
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
