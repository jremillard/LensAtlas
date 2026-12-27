"""US11194127B2/embodiment-4: miniature camera lens, 6 elements, 1.64 mm, f/2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.64 / 2.43

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.532, 0.28, (1.545, 56.1)),  # 1: stop
    (5.326, 0.534, None),
    (3.13, 0.266, (1.669, 19.4)),
    (6.139, 0.28, None),
    (9.166, 0.752, (1.544, 56)),  # 5
    (-0.898, 0.035, None),
    (3.344, 0.25, (1.669, 19.4)),
    (1.338, 0.435, None),
    (-3.058, 1.091, (1.544, 56)),
    (-0.868, 0.03, None),  # 10
    (1.006, 0.34, (1.657, 20.4)),
    (0.566, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.245, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.58735, 3.376e-01, -2.7338e-01, 1.8221e-01, -8.0369e-02, 0.0, 0.0, 0.0),
    2: (-89.414, 3.2806e-01, 2.3905e-01, -1.1079e+00, 1.7795e+00, 0.0, 0.0, 0.0),
    3: (-11.644, -2.7205e-02, 2.7059e-01, -5.8434e-01, 2.9495e-01, 0.0, 0.0, 0.0),
    4: (-77.102, 7.1257e-02, 9.7925e-02, -4.6462e-01, 3.0882e-01, 2.1852e-02, -3.3044e-03, 2.1488e-04),
    5: (-2.0476, -7.1674e-02, -2.4716e-01, -4.4775e-01, -1.0722e+00, -1.1836e+00, 2.6682e-01, 0.0),
    6: (-0.23028, 7.5193e-02, -7.2649e-01, 1.0747e+01, -6.1226e+01, 1.6866e+02, -2.3421e+02, 1.2877e+02),
    7: (-2.7207, -6.3029e-01, 1.3904e+00, -2.0099e+00, -7.2498e-01, 6.8509e+00, -9.3784e+00, 4.2517e+00),
    8: (-2.7421, -5.321e-01, 1.0719e+00, -1.5641e+00, 1.527e+00, -9.5023e-01, 3.3858e-01, -5.2709e-02),
    9: (2.368, 2.1829e-01, -4.1759e-01, 6.3066e-01, -5.3346e-01, 2.5283e-01, -6.2383e-02, 6.2531e-03),
    10: (-1.2812, 1.2378e-01, -3.845e-02, -1.6279e-01, 2.4478e-01, -1.3613e-01, 3.4313e-02, -3.2779e-03),
    11: (-7.3768, -1.2517e-01, -5.1318e-02, 8.3601e-02, -4.2511e-02, 1.0983e-02, -1.4244e-03, 7.3473e-05),
    12: (-3.3833, -1.8686e-01, 1.1622e-01, -5.0119e-02, 1.3959e-02, -2.3947e-03, 2.2566e-04, -8.8343e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11194127B2/embodiment-4")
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
