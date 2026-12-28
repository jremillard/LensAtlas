"""US11525983B2/embodiment-1: miniature camera lens, 5 elements, 6.25 mm, f/2.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.25 / 2.48
HALF_FIELD = 22.64

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.496, None),  # 1: stop
    (1.723, 0.928, (1.5444, 55.82)),
    (-22.226, 0.118, None),
    (3.018, 0.277, (1.67, 19.39)),
    (1.487, 0.449, None),  # 5
    (87.862, 0.298, (1.5444, 55.82)),
    (24.552, 1.523, None),
    (-3.686, 0.582, (1.67, 19.39)),
    (-3.015, 0.099, None),
    (-4.154, 0.326, (1.5444, 55.82)),  # 10
    (42.264, 0.534, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.372, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.1798, 6.02e-03, -1.006e-02, 3.743e-02, -7.309e-02, 8.589e-02, -5.967e-02, 2.359e-02, -4.6e-03, 2.8e-04),
    3: (58.121, 5.61e-03, 1.2272e-01, -2.9976e-01, 4.4509e-01, -4.127e-01, 2.2439e-01, -5.968e-02, 1.5e-03, 1.85e-03),
    4: (-22.515, -3.962e-02, 2.5731e-01, -6.8081e-01, 1.5244e+00, -2.47e+00, 2.7216e+00, -1.9565e+00, 8.2073e-01, -1.5071e-01),
    5: (0.98615, -2.2869e-01, 5.1457e-01, -2.1082e+00, 8.6195e+00, -2.3736e+01, 4.1976e+01, -4.5857e+01, 2.7984e+01, -7.3027e+00),
    6: (99.9, 7.381e-02, 6.048e-02, 3.613e-01, -1.0315e+00, 1.8156e+00, -1.9902e+00, 1.2529e+00, -4.1476e-01, 5.76e-02),
    7: (99.0, 1.0248e-01, 1.6812e-01, -4.7008e-01, 1.9855e+00, -5.1858e+00, 8.4931e+00, -8.3836e+00, 4.5519e+00, -1.0462e+00),
    8: (-4.0713, -7.901e-02, 2.0185e-01, -5.2189e-01, 7.2512e-01, -6.2311e-01, 3.4067e-01, -1.1642e-01, 2.277e-02, -1.93e-03),
    9: (1.6932, -2.1715e-01, 5.2027e-01, -7.775e-01, 6.9742e-01, -3.9637e-01, 1.4715e-01, -3.54e-02, 5.08e-03, -3.3e-04),
    10: (0.46095, -3.9425e-01, 6.6379e-01, -7.4271e-01, 5.4055e-01, -2.507e-01, 7.287e-02, -1.275e-02, 1.22e-03, -5e-05),
    11: (-99.0, -1.7349e-01, 1.4049e-01, -7.184e-02, 2.226e-02, -4.46e-03, 6.2e-04, -7e-05, 1e-05, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11525983B2/embodiment-1")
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
