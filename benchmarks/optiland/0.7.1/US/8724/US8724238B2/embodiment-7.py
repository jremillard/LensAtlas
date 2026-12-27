"""US8724238B2/embodiment-7: miniature camera lens, 5 elements, 3.18 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.18 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.085, None),  # 1: stop
    (1.29, 0.543, (1.544, 55.9)),
    (-32.516, 0.083, None),
    (-26.9, 0.266, (1.65, 21.4)),
    (4.767, 0.259, None),  # 5
    (-2.114, 0.572, (1.544, 55.9)),
    (-0.693, 0.168, None),
    (-0.6, 0.25, (1.64, 23.3)),
    (-0.855, 0.41, None),
    (-1.196, 0.399, (1.544, 55.9)),  # 10
    (-38.461, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.197, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.034911, -1.7325e-02, 1.0326e-01, -5.8894e-01, 9.4208e-01, -6.1037e-01, -1.6699e+00, 0.0),
    3: (-1.0, -2.8497e-01, -1.3869e-02, -5.1011e-01, -4.4222e-01, 1.2908e+00, -1.2066e+00, 0.0),
    4: (-1.0, -5.2426e-01, 3.7889e-01, -1.4628e+00, 1.5499e+00, 4.0778e-01, -4.7902e-01, 0.0),
    5: (2.9661, -3.3742e-01, 3.084e-01, -6.774e-01, 1.5954e-01, 1.1102e+00, -9.8384e-01, 0.0),
    6: (1.9105, -2.2922e-01, 2.9793e-01, 1.2007e-01, -5.6197e-01, -1.2634e+00, 3.319e+00, -2.4223e+00),
    7: (-0.50743, 7.4315e-01, -1.6136e-01, 1.6106e-01, 3.7553e-01, -2.5947e-01, 2.0093e-01, 3.085e-02),
    8: (-2.1012, 7.4176e-01, -8.7614e-01, 7.9648e-01, -6.2158e-01, 2.1502e-01, 1.829e-01, -1.995e-01),
    9: (-1.7534, 3.838e-01, -2.7668e-01, 1.8707e-01, 4.5549e-02, -8.4058e-02, -4.6003e-02, 3.5297e-02),
    10: (-1.9629, -3.861e-02, 1.0374e-01, -8.8898e-02, 4.641e-02, 2.3549e-02, -3.0954e-02, 7.5269e-03),
    11: (-1.0, -6.1734e-02, 4.334e-02, -3.7275e-02, 1.4132e-02, -1.5749e-03, -5.6401e-04, 1.4881e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8724238B2/embodiment-7")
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
