"""US11762172B2/embodiment-2: miniature camera lens, 8 elements, 8.937 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.937 / 2
HALF_FIELD = 21.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.911, None),  # 1: stop
    (2.861, 1.172, (1.5444, 55.82)),
    (9.893, 0.085, None),
    (23.02, 0.341, (1.64, 23.54)),
    (-152.705, 0.07, None),  # 5
    (6.541, 0.694, (1.5444, 55.82)),
    (-129.956, 0.07, None),
    (-16.875, 0.35, (1.661, 20.53)),
    (3.779, 0.722, None),
    (13.565, 0.424, (1.64, 23.54)),  # 10
    (464.366, 0.981, None),
    (-8.087, 0.42, (1.661, 20.53)),
    (-4.962, 0.156, None),
    (-7.946, 0.45, (1.5444, 55.82)),
    (23.9, 0.632, None),  # 15
    (6.659, 0.579, (1.5444, 55.82)),
    (4.664, 0.749, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.815, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.46355, -4.634e-04, 1.3055e-04, 2.2584e-04, -1.7625e-04, 4.6763e-05, -7.0029e-06, 6.9119e-07, -1.772e-08, -3.7688e-09),
    3: (-91.862, 8.7186e-03, -9.6477e-03, 6.1506e-03, -1.9674e-03, 4.0175e-04, -5.2759e-05, 3.7516e-06, -1.1794e-07, 1.736e-10),
    4: (-1000.0, 2.335e-02, -1.6241e-02, 1.1643e-02, -4.2415e-03, 9.7556e-04, -1.331e-04, 9.8607e-06, -2.6937e-07, -1.9836e-08),
    5: (992.03, 1.2836e-02, 2.104e-03, 7.8592e-04, -7.0918e-04, 2.3688e-04, -2.8423e-05, 3.7838e-06, -4.3446e-07, -7.8016e-08),
    6: (-3.1244, -9.6062e-03, 1.4615e-02, -7.9032e-03, 2.7202e-03, -5.7424e-04, 8.5337e-05, -6.2706e-06, -4.4499e-08, -7.7079e-08),
    7: (899.26, 6.8632e-03, -1.0358e-02, 4.9483e-03, -1.3881e-03, 3.0892e-04, -4.6764e-05, 1.1981e-06, -1.0711e-07, 1.1885e-07),
    8: (-537.57, 9.9854e-03, -1.3409e-02, 9.0381e-03, -3.3986e-03, 6.6544e-04, -3.5559e-05, -1.3182e-05, 2.2465e-06, 2.3738e-08),
    9: (0.67458, 1.0246e-02, -4.0529e-03, 5.9574e-03, -2.157e-03, 3.4357e-04, 7.3615e-05, -5.3548e-05, 1.5955e-05, -1.9546e-06),
    10: (21.46, -6.7616e-03, -1.7313e-03, 1.7666e-03, -1.0698e-03, 6.325e-04, -2.0022e-04, 3.4469e-05, -2.4137e-06, -2.6295e-08),
    11: (-999.99, -5.2509e-03, -2.1686e-03, -7.4829e-04, 5.7735e-04, -2.0964e-04, 6.1125e-05, -1.062e-05, 6.1464e-07, 4.0868e-08),
    12: (14.677, 1.7402e-03, -2.3627e-03, -2.9512e-05, -1.6538e-03, 1.0474e-03, -3.4473e-04, 4.2004e-05, -1.8865e-07, 3.5249e-07),
    13: (-2.9863, -1.2259e-02, 2.0741e-03, -1.7969e-03, -3.1157e-04, 3.0795e-04, -1.031e-04, 1.5407e-05, -1.1415e-06, 2.4495e-07),
    14: (13.213, -2.5271e-02, -2.5392e-03, 3.575e-03, -2.6337e-03, 1.0018e-03, -1.8514e-04, 1.6625e-05, -8.1675e-07, 9.9298e-08),
    15: (-197.4, -1.7975e-02, 5.7829e-03, -4.08e-03, 1.4903e-03, -2.8255e-04, 2.7766e-05, -1.1893e-06, 3.5277e-08, -3.3675e-09),
    16: (-97.764, -2.1387e-02, 4.7356e-03, -1.641e-03, 3.5799e-04, -4.6e-05, 3.6271e-06, -1.4273e-07, 1.459e-09, -6.7028e-12),
    17: (-34.27, -2.1541e-02, 3.0297e-03, -7.4227e-04, 1.1962e-04, -1.1424e-05, 6.8457e-07, -3.37e-08, 8.9793e-10, 4.6572e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11762172B2/embodiment-2")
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
