"""US9651759B2/embodiment-5: miniature camera lens, 6 elements, 3.16 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.16 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (-100.884, 0.2, (1.535, 55.7)),  # 1
    (24.236, 0.1, None),
    (INF, 0.229, None),  # 3: stop
    (1.882, 0.619, (1.535, 55.7)),
    (-3.393, 0.1, None),  # 5
    (26.136, 0.24, (1.64, 23.3)),
    (2.457, 0.512, None),
    (-6.103, 0.536, (1.535, 55.7)),
    (-1.923, 0.155, None),
    (-0.866, 0.235, (1.64, 23.3)),  # 10
    (-1.066, 0.11, None),
    (1.148, 0.692, (1.535, 55.7)),
    (0.858, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.179, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-90.0, -1.5513e-01, -5.69e-02, 2.0437e-01, -1.5315e-01, -9.1905e-02, 9.7885e-02, 0.0),
    2: (8.5588, -2.2916e-01, 3.4895e-03, 1.9964e-01, -2.1253e-01, 0.0, 0.0, 0.0),
    4: (-1.0142, -4.7366e-02, -6.1099e-02, 6.9461e-02, -4.9738e-02, 0.0, 0.0, 0.0),
    5: (-44.458, -9.3977e-02, 1.0375e-01, -9.4067e-02, -2.9284e-02, 5.7991e-02, -2.3946e-02, 0.0),
    6: (-79.287, -1.3623e-01, 1.8896e-01, 1.0595e-02, -1.2634e-01, 6.0854e-02, -7.334e-03, 0.0),
    7: (-20.107, -2.0534e-02, -1.2491e-03, 1.5135e-01, -1.9012e-01, 1.0356e-01, -2.4709e-02, 0.0),
    8: (-16.34, -6.2213e-02, 4.3882e-03, -4.8351e-02, -1.9409e-02, 6.968e-03, 6.9703e-02, -3.4312e-02),
    9: (0.90865, -7.4445e-02, -7.7559e-03, 1.8166e-02, 2.8734e-02, -6.3193e-03, -1.7508e-03, 0.0),
    10: (-4.626, -1.6384e-01, -2.8094e-02, 1.5037e-01, -4.6361e-02, -1.2751e-02, 2.4978e-03, 8.893e-04),
    11: (-0.54072, 1.656e-01, -2.4007e-02, 3.7319e-03, 9.1089e-03, -8.4586e-04, -1.7215e-03, 8.0427e-04),
    12: (-8.6276, -9.5989e-02, 4.7671e-02, -3.9926e-02, 2.1114e-02, -5.9157e-03, 8.5235e-04, -5.0303e-05),
    13: (-3.9123, -5.9718e-02, 2.3256e-02, -8.7862e-03, 2.209e-03, -3.5658e-04, 3.3239e-05, -1.3518e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9651759B2/embodiment-5")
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
