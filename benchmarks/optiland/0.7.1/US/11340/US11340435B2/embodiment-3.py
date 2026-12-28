"""US11340435B2/embodiment-3: miniature camera lens, 6 elements, 3.332 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.332 / 1.8
HALF_FIELD = 42.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.229, None),  # 1: stop
    (2.05, 0.353, (1.5445, 55.99)),
    (3.134, 0.085, None),
    (2.068, 0.363, (1.6614, 20.41)),
    (1.912, 0.231, None),  # 5
    (5.258, 0.508, (1.5445, 55.99)),
    (-15.646, 0.221, None),
    (5.879, 0.25, (1.6355, 23.97)),
    (2.63, 0.142, None),
    (13.173, 1.145, (1.5445, 55.99)),  # 10
    (-0.977, 0.182, None),
    (8.215, 0.48, (1.5352, 56.12)),
    (0.846, 0.555, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.274, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.80355, -1.1896e-02, 2.276e-02, 1.6055e-02, -3.8478e-02, 3.6189e-02, 0.0, 0.0),
    3: (-16.637, -1.9459e-01, 4.0809e-01, -4.6095e-01, 3.3905e-01, -1.0792e-01, 0.0, 0.0),
    4: (0.78072, -3.33e-01, 3.1726e-01, -1.9766e-01, -7.603e-02, 2.2821e-01, -1.3931e-01, 0.0),
    5: (-0.81584, -1.1809e-01, -4.7495e-03, 2.4035e-01, -4.3359e-01, 3.3952e-01, -1.1778e-01, 0.0),
    6: (18.472, -2.9254e-02, -3.6039e-02, -4.7478e-02, 8.0904e-02, -7.9782e-02, 0.0, 0.0),
    7: (-90.0, -2.1789e-02, -2.0765e-01, 5.2594e-01, -1.0219e+00, 1.0818e+00, -6.1122e-01, 1.4402e-01),
    8: (17.296, -2.1262e-01, -9.3293e-02, 3.4482e-01, -5.6858e-01, 4.147e-01, -1.0414e-01, 0.0),
    9: (-17.118, -1.1263e-01, 2.4965e-02, 2.521e-02, -6.5219e-02, 5.1301e-02, -1.5584e-02, 1.5222e-03),
    10: (-90.0, -3.212e-02, 4.315e-02, -4.109e-02, 2.2919e-02, -6.789e-03, 7.9115e-04, 0.0),
    11: (-4.9673, -1.9915e-01, 2.4351e-01, -2.297e-01, 1.4099e-01, -4.6875e-02, 7.8005e-03, -5.1409e-04),
    12: (-59.739, -1.6022e-01, 6.8161e-02, -2.3279e-02, 7.4708e-03, -1.5352e-03, 1.6368e-04, -6.9621e-06),
    13: (-4.4422, -8.0604e-02, 3.6688e-02, -1.1652e-02, 2.3833e-03, -3.0312e-04, 2.1597e-05, -6.5111e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11340435B2/embodiment-3")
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
