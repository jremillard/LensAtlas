"""US10641998B2/table-3: miniature camera lens, 6 elements, 1.791 mm, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.791 / 2.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (36.56901, 0.321, (1.5439, 55.95)),  # 1: stop
    (4.58916, 0.225, None),
    (-6.5634, 0.312, (1.5439, 55.95)),
    (-3.79022, 0.0, None),
    (-15.5557, 0.403, (1.5439, 55.95)),  # 5
    (-2.36527, 0.067, None),
    (2.38548, 0.236, (1.6614, 20.41)),
    (2.14829, 0.102, None),
    (-8.29789, 1.129, (1.5439, 55.95)),
    (-0.62158, 0.061, None),  # 10
    (1.36992, 0.357, (1.6355, 23.97)),
    (0.49638, 0.54, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.352, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (150.0, 2.4149e-01, -1.1741e-01, -2.2654e-02, 1.2681e-01, -2.3265e-01, 1.8629e-01, -6.5753e-02),
    2: (20.625, 3.4068e-01, 2.1682e-01, -2.1374e+00, 4.8259e+00, -7.5422e+00, 2.9895e+00, 2.458e+00),
    3: (-24.9, 3.1838e-02, -1.4676e-01, -3.0706e-02, 3.2422e-01, 1.7595e+00, 2.4323e+00, -1.5642e+01),
    4: (-60.722, 3.5649e-02, 2.0343e-01, -7.3755e-01, 7.5005e+00, 9.4921e+01, 3.5506e+02, -4.7229e+03),
    5: (0.0, -3.0462e-03, -6.8119e-01, 1.1322e+00, 3.2503e+00, -2.6269e+01, -9.184e+01, 9.5053e+02),
    6: (6.7855, -1.2887e+00, 4.4848e+00, -1.529e+01, 2.9185e+01, -2.288e+01, 2.1935e-01, -1.425e+01),
    7: (5.1938, -1.498e+00, 3.5628e+00, -1.0655e+01, 2.0556e+01, -1.7588e+01, 4.8203e+00, -1.4252e+00),
    8: (-17.415, -1.2689e-01, -5.8253e-01, 2.4926e+00, -5.2313e+00, 5.1041e+00, -1.7596e+00, -6.3753e-03),
    9: (41.374, 2.9563e-01, -6.9171e-01, 1.8418e+00, -3.5193e+00, 3.3105e+00, -1.196e+00, -8.232e-03),
    10: (-2.0, 1.8648e-01, -9.8736e-01, 1.8638e+00, -2.1039e+00, 1.3602e+00, -3.7344e-01, 3.5981e-03),
    11: (-22.713, -3.1371e-02, -6.7103e-01, 1.1639e+00, -1.0954e+00, 5.3907e-01, -1.32e-01, 1.4095e-02),
    12: (-3.7937, -2.2556e-01, 1.3988e-01, -4.0814e-02, -1.1552e-02, 1.2331e-02, -3.5216e-03, 3.5939e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10641998B2/table-3")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
