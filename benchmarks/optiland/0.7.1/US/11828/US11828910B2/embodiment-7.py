"""US11828910B2/embodiment-7: miniature camera lens, 5 elements, 3.64 mm, f/2.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.64 / 2.47

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.141, None),  # 1: stop
    (1.42, 0.416, (1.545, 56.1)),
    (9.61, 0.111, None),
    (99.01, 0.234, (1.669, 19.5)),
    (4.734, 0.19, None),  # 5
    (INF, 0.177, None),
    (-17.018, 0.356, (1.566, 37.4)),
    (-60.706, 0.454, None),
    (3.477, 0.369, (1.544, 56)),
    (-4.521, 0.505, None),  # 10
    (5.805, 0.351, (1.534, 55.9)),
    (1.13, 0.541, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.24, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-17.888, 6.9451e-01, -2.1969e+00, 5.5431e+00, -9.9613e+00, 9.8979e+00, -4.28e+00, 0.0, 0.0, 0.0),
    3: (0.0, -2.2308e-01, 1.6051e-01, -2.8791e-01, 1.0032e+00, -2.2246e+00, 1.8442e+00, -5.2699e-01, 0.0, 0.0),
    4: (0.0, -1.911e-01, 7.2446e-01, -6.9733e-01, 1.1698e+00, -1.8137e+00, 9.9249e-01, 0.0, 0.0, 0.0),
    5: (0.0, -5.9421e-02, 4.5248e-01, 1.0675e+00, -5.9106e+00, 1.3824e+01, -1.5725e+01, 6.7721e+00, 0.0, 0.0),
    7: (0.0, -4.1072e-01, 2.1702e-01, 1.2148e-01, -1.126e+00, 2.4408e+00, -1.3402e+00, 0.0, 0.0, 0.0),
    8: (0.0, -4.1751e-01, 3.4367e-01, -9.9788e-01, 2.7336e+00, -4.5956e+00, 4.5426e+00, -2.2692e+00, 4.3416e-01, 0.0),
    9: (0.0, 5.2045e-02, -1.7935e-01, 2.074e-01, -2.125e-01, 1.4592e-01, -6.1042e-02, 1.3822e-02, -1.2718e-03, 0.0),
    10: (-99.0, 8.2099e-02, 5.3603e-03, -4.2759e-02, 2.3877e-02, -6.2962e-03, 8.4105e-04, -4.5939e-05, 0.0, 0.0),
    11: (0.0, -4.9841e-01, 3.2912e-01, -7.7961e-02, -7.0696e-03, 8.8895e-03, -2.3669e-03, 3.2071e-04, -2.2795e-05, 6.7639e-07),
    12: (-6.0655, -2.4432e-01, 1.8204e-01, -9.003e-02, 3.0401e-02, -6.9349e-03, 9.9239e-04, -7.8437e-05, 2.5801e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11828910B2/embodiment-7")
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
