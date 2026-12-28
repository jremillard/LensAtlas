"""US12366728B2/embodiment-2: wide-angle lens, 5 elements, 1.207 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 1005.0
STOP = 5
EPD = 1.207 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.519, 0.309, (1.535, 55.751)),  # 1
    (0.734, 0.353, None),
    (1.011, 0.567, (1.671, 19.244)),
    (1.676, 0.252, None),
    (INF, 0.05, None),  # 5: stop
    (2.921, 0.833, (1.535, 55.751)),
    (-0.947, 0.05, None),
    (-2.258, 0.352, (1.661, 20.37)),
    (19.365, 0.388, None),
    (0.822, 0.799, (1.535, 55.751)),  # 10
    (2.145, 0.296, None),
    (INF, 0.21, (1.517, 64.167)),
    (INF, 0.36, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (51.35, 1.576e-01, -2.761e-01, 3.044e-01, -2.146e-01, 1.008e-01, -3.109e-02, 5.958e-03, -6.286e-04, 2.677e-05),
    2: (-1.291, 3.118e-01, -9.886e-01, 3.715e+00, -1.732e+01, 5.145e+01, -8.628e+01, 8.154e+01, -3.918e+01, 6.893e+00),
    3: (0.08018, -7.003e-02, -1.847e-01, 1.42e+00, -8.196e+00, 2.606e+01, -3.259e+01, -7.013e+00, 5.61e+01, -3.892e+01),
    4: (6.238, 2.076e-01, -4.431e-02, -8.944e-01, 7.837e+01, -7.277e+02, 3.274e+03, -7.028e+03, 4.521e+03, 2.797e+03),
    6: (2.193, 1.218e-01, -3.23e+00, 6.555e+01, -8.424e+02, 6.548e+03, -3.134e+04, 8.933e+04, -1.377e+05, 8.714e+04),
    7: (0.2265, -6.698e-01, 1.121e+01, -1.019e+02, 5.508e+02, -1.952e+03, 4.516e+03, -6.514e+03, 5.285e+03, -1.833e+03),
    8: (-3.534, -1.473e+00, 1.447e+01, -1.066e+02, 5.074e+02, -1.656e+03, 3.643e+03, -5.161e+03, 4.258e+03, -1.546e+03),
    9: (-76.38, -1.455e+00, 6.787e+00, -2.569e+01, 7.093e+01, -1.38e+02, 1.82e+02, -1.536e+02, 7.456e+01, -1.576e+01),
    10: (-3.847, -1.693e-01, 4.304e-01, -8.465e-01, 1.054e+00, -8.652e-01, 4.646e-01, -1.572e-01, 3.031e-02, -2.522e-03),
    11: (-4.24, -7.3e-02, 4.602e-02, -5.199e-02, 2.83e-02, -4.812e-03, -1.871e-03, 1.074e-03, -2.099e-04, 1.584e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12366728B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
