"""US11754814B2/example-3: miniature camera lens, 5 elements, 2.69 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 2.69 / 2
HALF_FIELD = 42.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.095, None),  # 1: stop
    (1.7241, 0.6394, (1.544, 55.86)),
    (24.5198, 0.2645, None),
    (-7.0905, 0.3826, (1.671, 19.45)),
    (-159.8378, 0.2036, None),  # 5
    (-2.4555, 0.4843, (1.544, 55.86)),
    (-0.9741, 0.0418, None),
    (8.6888, 0.29, (1.671, 19.48)),
    (4.3039, 0.2078, None),
    (1.0679, 0.33, (1.544, 55.86)),  # 10
    (0.6611, 0.4, None),
    (INF, 0.21, (1.563, 51.3)),
    (INF, 0.3964, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -3.992709e-02, 9.175217e-02, -6.2853085e-01, 1.288895e+00, -1.211958e+00, 1.500982e-03, 0.0, 0.0, 0.0),
    3: (0.0, -1.733135e-01, -8.4132886e-02, -1.526177e-01, -1.551019e-01, 5.828682e-01, -4.717218e-01, 0.0, 0.0, 0.0),
    4: (0.0, -3.877875e-01, 3.007925e-01, -1.803132e+00, 2.795328e+00, -1.09987e+00, -1.661425e-01, 0.0, 0.0, 0.0),
    5: (0.0, -2.742323e-01, 6.336667e-01, -1.338173e+00, 1.427221e+00, -7.8553776e-01, 1.8e-01, 0.0, 0.0, 0.0),
    6: (0.0, -3.22101e-01, 1.150857e+00, -5.567719e-01, -2.112198e+00, 3.973062e+00, -2.872331e+00, 7.8268e-01, 0.0, 0.0),
    7: (-4.118862, -6.471027e-01, 1.754452e+00, -3.222746e+00, 4.293519e+00, -3.542476e+00, 1.564534e+00, -2.726496e-01, 0.0, 0.0),
    8: (-1.0, 2.256261e-01, -2.302546e-01, -2.277997e-01, 5.692864e-01, -4.642349e-01, 1.9135095e-01, -2.878091e-02, 0.0, 0.0),
    9: (0.0, 3.577367e-01, -7.97484e-01, 8.431325e-01, -5.876331e-01, 2.742723e-01, -8.606225e-02, 1.821358e-02, -2.431615e-03, 1.5358025e-04),
    10: (-10.56317, -7.956763e-02, -1.959566e-01, 2.159353e-01, -9.658822e-02, 2.356055e-02, -3.119005e-03, 1.798368e-04, 1.581286e-06, -4.577922e-07),
    11: (-4.1719375, -1.649996e-01, 4.433314e-02, 1.560209e-02, -2.565796e-02, 1.480276e-02, -4.88318e-03, 8.269084e-04, -7.533516e-05, 2.716481e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11754814B2/example-3")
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
