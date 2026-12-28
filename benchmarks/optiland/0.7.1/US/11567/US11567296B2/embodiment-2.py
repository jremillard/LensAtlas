"""US11567296B2/embodiment-2: miniature camera lens, 4 elements, 2.808 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.808 / 2.04
HALF_FIELD = 38.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.14, None),  # 1: stop
    (1.528, 0.759, (1.5444, 55.82)),
    (-13.487, 0.267, None),
    (-1.969, 0.373, (1.6359, 23.82)),
    (-12.614, 0.246, None),  # 5
    (6.448, 0.657, (1.5444, 55.82)),
    (-0.813, 0.076, None),
    (3.024, 0.315, (1.5438, 56.03)),
    (0.563, 0.5, None),
    (INF, 0.21, (1.5168, 64.17)),  # 10
    (INF, 0.367, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-5.4508, 1.117e-01, 7.1354e-01, -7.6533e+00, 3.5458e+01, -8.9505e+01, 1.1602e+02, -6.0915e+01),
    3: (-389.83, -2.5161e-01, -1.0676e-01, 4.0786e-02, -9.0888e-01, 2.4631e+00, -1.6716e-01, -3.0983e+00),
    4: (-12.922, -6.8273e-01, 7.0158e-01, -2.5226e+00, 1.0592e+01, -2.1453e+01, 2.5675e+01, -1.5112e+01),
    5: (-13.701, -1.875e-01, -8.3992e-01, 5.4376e+00, -1.4614e+01, 2.2458e+01, -1.7874e+01, 5.7001e+00),
    6: (-180.63, 1.8975e-01, -6.3765e-01, 1.1639e+00, -1.205e+00, 7.0137e-01, -2.0992e-01, 2.1982e-02),
    7: (-1.1361, 8.5652e-01, -1.6825e+00, 2.2251e+00, -1.6522e+00, 6.9144e-01, -1.5692e-01, 1.5261e-02),
    8: (-200.74, -3.2423e-01, -8.3737e-02, 4.4959e-01, -3.5549e-01, 1.3231e-01, -2.4639e-02, 1.8588e-03),
    9: (-4.9106, -3.0067e-01, 2.9931e-01, -2.1557e-01, 1.0291e-01, -3.04e-02, 4.8959e-03, -3.2404e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11567296B2/embodiment-2")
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
