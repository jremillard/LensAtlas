"""US11209619B2/embodiment-6: miniature camera lens, 3 elements, 2.295 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.295 / 2.2
HALF_FIELD = 38.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.094, None),  # 1: stop
    (1.052, 0.611, (1.5446, 56.04)),
    (91.521, 0.176, None),
    (-0.795, 0.333, (1.6614, 20.41)),
    (-1.316, 0.346, None),  # 5
    (0.753, 0.343, (1.5352, 56.12)),
    (0.832, 0.746, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.176, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-41.325, 3.0633e+00, -2.268e+01, 1.0269e+02, -1.2737e+02, -9.4541e+02, 4.163e+03, -5.1254e+03),
    3: (956.51, -2.0468e+00, 3.3345e+01, -4.6814e+02, 3.5831e+03, -1.5712e+04, 3.6938e+04, -3.5983e+04),
    4: (-22.881, -5.8428e+00, 4.1439e+01, -2.699e+02, 1.3266e+03, -4.4448e+03, 1.0214e+04, -1.2229e+04),
    5: (0.64452, -9.1174e-01, -5.0463e-01, 5.2621e+01, -3.6372e+02, 1.2942e+03, -2.2721e+03, 1.5489e+03),
    6: (-4.4191, -5.0911e-01, 3.2927e-01, -1.1683e-02, -2.3267e-02, -5.7405e-02, 4.4752e-02, -8.6939e-03),
    7: (-0.86872, -9.3602e-01, 8.0503e-01, -4.7687e-01, 9.2224e-02, 7.436e-02, -5.1566e-02, 9.3848e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11209619B2/embodiment-6")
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
