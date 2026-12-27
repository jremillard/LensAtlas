"""US9268116B2/embodiment-12: miniature camera lens, 6 elements, 3.78 mm, f/2.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.78 / 2.37

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.23, None),  # 1: stop
    (1.424, 0.487, (1.544, 55.9)),
    (72.464, 0.078, None),
    (-5.202, 0.25, (1.64, 23.3)),
    (17.3, 0.275, None),  # 5
    (6.502, 0.25, (1.64, 23.3)),
    (4.667, 0.173, None),
    (-3.877, 0.432, (1.544, 55.9)),
    (-2.996, 0.05, None),
    (-5.426, 0.649, (1.544, 55.9)),  # 10
    (-1.323, 0.439, None),
    (-4.075, 0.428, (1.535, 55.7)),
    (1.622, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.362, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.186, 1.4309e-01, -6.8092e-02, 2.3343e-01, -6.7075e-01, 9.1897e-01, -5.511e-01),
    3: (-1.0, -5.8722e-02, 1.3043e-01, -8.3615e-02, -3.8003e-01, 6.4186e-01, -3.1146e-01),
    4: (-19.752, -2.5769e-02, 1.6764e-01, 2.0911e-01, -1.3141e+00, 1.8762e+00, -7.8596e-01),
    5: (-1.0, -4.2022e-02, 1.7624e-01, -1.5191e-01, -8.21e-02, 1.8617e-01, -5.5168e-02),
    6: (3.0, -4.0858e-01, 6.2202e-02, -3.7457e-01, 6.8794e-01, -3.7468e-01, 3.9927e-04),
    7: (-0.11641, -2.562e-01, -2.0156e-02, 8.3559e-02, 8.3844e-02, -1.8729e-02, 1.7876e-03),
    8: (2.6583, -5.0007e-03, 1.7894e-02, 1.2192e-02, -2.6533e-03, 3.3289e-03, -8.3227e-04),
    9: (-11.811, -3.1496e-02, -2.8039e-02, -6.5335e-03, 2.7377e-03, 3.5295e-03, 2.8157e-04),
    10: (0.0, 1.2262e-01, -1.2759e-02, -1.3257e-01, 1.3392e-01, -6.3948e-02, 1.2151e-02),
    11: (-5.6834, -2.5942e-02, 1.6272e-01, -1.1059e-01, 3.2585e-02, -4.549e-03, 2.2973e-04),
    12: (0.98447, -3.6539e-02, -2.1476e-02, 2.5661e-02, -7.4758e-03, 9.2543e-04, -5.657e-05),
    13: (-8.7092, -7.1337e-02, 2.4236e-02, -7.0965e-03, 1.3491e-03, -1.6795e-04, 9.5421e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9268116B2/embodiment-12")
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
