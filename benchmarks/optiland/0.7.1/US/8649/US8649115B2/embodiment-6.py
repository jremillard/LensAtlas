"""US8649115B2/embodiment-6: miniature camera lens, 5 elements, 3.08 mm, f/2.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.08 / 2.66

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.02, None),  # 1: stop
    (5.974, 0.448, (1.535, 56.3)),
    (-1.914, 0.107, None),
    (-9.517, 0.283, (1.65, 21.4)),
    (-17.18, 0.348, None),  # 5
    (-2.338, 0.24, (1.65, 21.4)),
    (-13.63, 0.11, None),
    (-15.553, 1.138, (1.514, 56.8)),
    (-0.684, 0.178, None),
    (-67.567, 0.414, (1.535, 56.3)),  # 10
    (0.703, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.254, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-41.759, -1.3075e-01, -1.3034e-01, -2.061e-01, -2.3026e-01, 3.5256e-02, -7.8809e-02),
    3: (-13.712, -3.079e-01, -1.0666e-01, 1.9409e-01, -2.3853e-01, -2.9449e-01, 1.4814e-01),
    4: (-34.318, -1.0239e-02, -4.1099e-01, 5.8749e-01, -9.5456e-01, 1.2848e+00, -3.2624e-01),
    5: (-1.0, -7.438e-02, -3.4313e-01, 3.6668e-01, -3.2468e-01, 2.1951e-01, 0.0),
    6: (-9.5988, -1.4354e-01, -7.2286e-02, 3.8259e-02, 3.9653e-01, -2.5128e-01, 1.7411e-01),
    7: (-9.7364, 2.6119e-02, -6.8925e-02, 1.4874e-01, -4.6764e-02, -8.7201e-03, 2.4442e-02),
    8: (-3.4086, -1.9039e-02, 1.2546e-01, -2.3689e-01, 2.6811e-01, -1.3433e-01, -3.4449e-03),
    9: (-3.5033, -1.934e-01, 2.1955e-01, -1.6249e-01, 6.295e-02, 1.8491e-03, -1.5125e-04),
    10: (-50.0, -7.1273e-02, 5.5718e-03, -9.0045e-04, 1.2268e-03, 1.4068e-04, 5.924e-06),
    11: (-5.1537, -7.4867e-02, 2.8479e-02, -9.3437e-03, 1.7506e-03, -1.7093e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8649115B2/embodiment-6")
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
