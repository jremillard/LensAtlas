"""US12130411B2/embodiment-3: miniature camera lens, 6 elements, 4.182 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.182 / 1.85
HALF_FIELD = 41.465

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.343, None),  # 1: stop
    (1.753, 0.707, (1.5357, 74.64)),
    (4.645, 0.145, None),
    (7.442, 0.209, (1.67, 19.39)),
    (5.243, 0.296, None),  # 5
    (-59.1, 0.434, (1.5444, 55.82)),
    (-86.897, 0.133, None),
    (3.589, 0.226, (1.6153, 25.94)),
    (3.106, 0.37, None),
    (6.053, 0.819, (1.5444, 55.82)),  # 10
    (-2.065, 0.472, None),
    (-3.559, 0.461, (1.5444, 55.82)),
    (2.048, 0.469, None),
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 0.317, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.20349, 8.1332e-03, 5.8542e-03, -2.4572e-02, 8.152e-02, -1.43e-01, 1.48e-01, -8.9734e-02, 2.9329e-02, -4.0112e-03),
    3: (8.9833, -6.4829e-02, 6.9381e-02, -1.3464e-01, 8.8492e-03, 4.3487e-01, -8.1176e-01, 6.9464e-01, -2.9396e-01, 4.8682e-02),
    4: (-18.985, -9.3331e-02, 4.3861e-02, 1.0555e-01, -4.1339e-01, 9.3534e-01, -1.1916e+00, 8.5474e-01, -3.1891e-01, 4.7249e-02),
    5: (20.753, -8.039e-02, 1.1165e-02, 2.3721e-01, -1.1162e+00, 3.4342e+00, -6.4392e+00, 7.0787e+00, -4.2104e+00, 1.0487e+00),
    6: (2793.0, -6.7414e-02, 1.2354e-01, -8.1848e-01, 2.1816e+00, -3.1049e+00, 1.6609e+00, 1.0014e+00, -1.7105e+00, 6.2373e-01),
    7: (3140.9, -1.8112e-01, 2.6067e-01, -5.1535e-01, 6.0163e-01, -3.2327e-01, -2.5271e-01, 5.582e-01, -3.5751e-01, 8.2119e-02),
    8: (-69.014, -2.8258e-01, 1.5999e-01, 1.7127e-01, -8.5374e-01, 1.4382e+00, -1.3356e+00, 7.3115e-01, -2.2219e-01, 2.8793e-02),
    9: (-49.615, -1.8365e-01, -1.2802e-02, 2.5221e-01, -4.4075e-01, 4.2614e-01, -2.3602e-01, 7.4238e-02, -1.2393e-02, 8.5538e-04),
    10: (-57.122, 1.341e-02, -5.0185e-02, 6.6289e-02, -6.1844e-02, 3.5986e-02, -1.3122e-02, 2.8217e-03, -3.2549e-04, 1.5958e-05),
    11: (-1.1673, 8.029e-02, -6.3126e-02, 7.2285e-02, -5.1567e-02, 2.2604e-02, -6.4549e-03, 1.1708e-03, -1.2199e-04, 5.5374e-06),
    12: (-0.25299, -1.4527e-01, 7.9207e-02, -2.3776e-02, 5.1734e-03, -8.1142e-04, 8.7499e-05, -6.1502e-06, 2.5693e-07, -4.5007e-09),
    13: (-10.931, -9.0926e-02, 5.357e-02, -2.489e-02, 8.1654e-03, -1.8154e-03, 2.6078e-04, -2.2867e-05, 1.1065e-06, -2.2551e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12130411B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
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
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
