"""US11209625B2/embodiment-3: miniature camera lens, 6 elements, 3.287 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.287 / 2.15
HALF_FIELD = 44.76

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (1.941, 0.382, (1.5445, 55.99)),
    (13.645, 0.15, None),
    (-25.123, 0.288, (1.5445, 55.99)),
    (-27.964, 0.051, None),  # 5
    (9.003, 0.255, (1.6613, 20.37)),
    (5.657, 0.303, None),
    (-3.775, 0.444, (1.5352, 56.09)),
    (-1.951, 0.226, None),
    (-0.766, 0.266, (1.6713, 19.24)),  # 10
    (-1.074, 0.017, None),
    (1.045, 0.841, (1.5352, 56.09)),
    (1.028, 1.054, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (2.3727, -7.3335e-02, -8.6929e-02, 1.0722e-01, -2.3316e-01, -5.0114e-01, 1.5266e+00, -1.2079e+00),
    3: (-114.62, -6.6521e-02, -1.2487e-02, -1.2322e-01, 4.6414e-02, -3.1883e-01, 9.0214e-01, -8.7611e-01),
    4: (693.06, 2.0256e-02, 5.0433e-03, 5.5788e-02, -2.459e-01, -7.7699e-01, 2.4214e+00, -2.1348e+00),
    5: (-94.289, -5.7238e-02, -6.1792e-02, -3.4883e-02, 2.934e-02, -2.0565e-01, 2.277e-01, -1.2795e-01),
    6: (-7.1847, -1.8427e-01, -1.2502e-01, -6.4255e-02, 1.7185e-01, 2.0602e-01, 1.8836e-03, -1.3661e-01),
    7: (-13.447, -6.2213e-02, -9.3754e-02, 6.8543e-04, 8.7107e-02, 3.2725e-02, -6.1982e-02, 4.209e-02),
    8: (-10.385, -1.0615e-01, 2.9249e-02, -1.938e-02, -6.8995e-02, -1.324e-02, 8.7337e-02, -1.7028e-02),
    9: (1.4535, -1.0245e-01, 5.6518e-02, 1.5514e-02, -5.2761e-04, 8.8711e-03, 7.0134e-03, -7.7098e-04),
    10: (-5.7701, -1.3487e-02, 3.3703e-04, 1.1647e-02, -9.5999e-05, -4.9058e-03, -1.4524e-03, 9.2075e-04),
    11: (-4.0384, 5.1759e-02, -1.4561e-02, -1.8252e-03, 3.8469e-04, 3.711e-04, -7.534e-06, -4.6971e-05),
    12: (-7.5758, -6.8837e-02, 1.0579e-02, 8.2308e-05, -4.6638e-05, -4.7931e-06, -1.8897e-06, 2.9017e-07),
    13: (-4.6518, -3.8677e-02, 7.1671e-03, -9.6674e-04, 4.9915e-05, -8.5745e-08, -1.4224e-08, -3.5648e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11209625B2/embodiment-3")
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
