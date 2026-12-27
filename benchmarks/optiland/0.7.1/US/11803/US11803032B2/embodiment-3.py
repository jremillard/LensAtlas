"""US11803032B2/embodiment-3: miniature camera lens, 5 elements, 3.294 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.294 / 2.5
HALF_FIELD = 41.075

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.055, None),  # 1: stop
    (2.388, 1.149, (1.5444, 55.82)),
    (-4.202, 0.163, None),
    (3.26, 0.221, (1.67, 19.39)),
    (2.175, 0.374, None),  # 5
    (-1.17, 0.236, (1.67, 19.39)),
    (-1.338, 0.078, None),
    (3.346, 0.669, (1.5444, 55.82)),
    (-2.345, 0.273, None),
    (-21.681, 0.3, (1.5346, 55.69)),  # 10
    (1.027, 0.364, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.344, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-17.029, 8.835e-02, 1.1628e-01, -3.2887e+00, 2.5071e+01, -1.1787e+02, 3.4987e+02, -6.3503e+02, 6.4221e+02, -2.7711e+02),
    3: (-9.1968, -4.1435e-01, 8.5959e-01, -4.5195e+00, 2.5926e+01, -9.6146e+01, 2.206e+02, -3.0553e+02, 2.3452e+02, -7.6725e+01),
    4: (-80.232, -3.2024e-01, -5.1709e-01, 9.8735e-01, 6.951e+00, -2.9716e+01, 5.3778e+01, -5.257e+01, 2.6957e+01, -5.7178e+00),
    5: (-62.889, 4.272e-01, -2.9176e+00, 1.0099e+01, -2.2713e+01, 3.5877e+01, -3.917e+01, 2.7166e+01, -1.0072e+01, 1.2451e+00),
    6: (-10.6902, 4.1667e-02, 1.8096e+00, -1.3679e+01, 5.3507e+01, -1.301e+02, 2.0078e+02, -1.909e+02, 1.017e+02, -2.3241e+01),
    7: (-8.2176, 5.6063e-01, -2.5318e+00, 5.4925e+00, -6.835e+00, 4.6294e+00, -2.0512e+00, 2.148e+00, -2.3271e+00, 8.8522e-01),
    8: (-5.6425, 6.1558e-01, -3.2029e+00, 8.5902e+00, -1.5251e+01, 1.8321e+01, -1.4752e+01, 7.6062e+00, -2.2657e+00, 2.9548e-01),
    9: (-0.70101, 5.1344e-01, -1.0662e+00, 1.4475e+00, -1.1921e+00, 6.1235e-01, -1.9812e-01, 3.8999e-02, -4.2185e-03, 1.8913e-04),
    10: (97.298, -3.2796e-01, -3.3992e-03, 3.7386e-01, -3.4182e-01, 1.52e-01, -3.9427e-02, 6.1219e-03, -5.3187e-04, 2.0021e-05),
    11: (-7.8494, -2.9052e-01, 3.1099e-01, -2.4383e-01, 1.3989e-01, -5.6477e-02, 1.5037e-02, -2.4659e-03, 2.2378e-04, -8.563e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11803032B2/embodiment-3")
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
