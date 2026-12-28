"""US11460674B2/embodiment-1: miniature camera lens, 5 elements, 3.54 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.54 / 1.65
HALF_FIELD = 38.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.42, None),  # 1: stop
    (1.401, 0.681, (1.5444, 55.82)),
    (5.841, 0.081, None),
    (-42.846, 0.22, (1.661, 20.53)),
    (8.592, 0.37, None),  # 5
    (-8.365, 0.289, (1.661, 20.53)),
    (-13.282, 0.401, None),
    (-10.668, 0.611, (1.5444, 55.82)),
    (-1.2, 0.343, None),
    (-17.529, 0.3, (1.5236, 55.69)),  # 10
    (1.178, 0.374, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.41, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.36497, -2.8379e-02, 1.3427e-01, -5.837e-01, 1.3371e+00, -1.7308e+00, 1.1794e+00, -3.3603e-01),
    3: (-42.31, -4.772e-02, 8.292e-02, -2.9694e-01, 8.6377e-01, -1.2444e+00, 7.9815e-01, -1.8403e-01),
    4: (90.0, -8.8538e-02, 1.8219e-01, -1.0639e-01, 5.9689e-02, -6.1124e-02, -2.959e-02, 6.4136e-02),
    5: (37.872, -3.3913e-02, 2.3451e-01, -6.5602e-01, 2.3549e+00, -5.2024e+00, 5.7643e+00, -2.5235e+00),
    6: (89.997, -2.1865e-01, -2.6155e-02, -2.286e-01, 5.8066e-01, -5.9405e-01, -3.9307e-01, 6.7437e-01),
    7: (52.987, -1.5906e-01, -1.7553e-01, 5.6398e-01, -1.3783e+00, 2.0121e+00, -1.6107e+00, 5.6071e-01),
    8: (-71.393, 1.668e-02, -1.2803e-01, 1.7304e-01, -1.6357e-01, 1.0013e-01, -3.7054e-02, 5.9228e-03),
    9: (-0.88974, 1.845e-01, -1.9936e-01, 1.7422e-01, -5.7103e-02, -4.4886e-03, 6.2524e-03, -9.6687e-04),
    10: (52.918, -3.1436e-01, 2.2804e-01, -8.7357e-02, 2.1893e-02, -3.5953e-03, 3.5042e-04, -1.5251e-05),
    11: (-7.3112, -1.7397e-01, 1.2128e-01, -5.7558e-02, 1.7327e-02, -3.2273e-03, 3.3468e-04, -1.4517e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11460674B2/embodiment-1")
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
