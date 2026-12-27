"""US8780466B2/embodiment-5: miniature camera lens, 5 elements, 2.2 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.2 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.458, 0.358, (1.544, 55.9)),  # 1
    (5.62, 0.011, None),
    (INF, 0.185, None),  # 3: stop
    (1.593, 0.22, (1.64, 23.3)),
    (1.11, 0.19, None),  # 5
    (-43.271, 0.532, (1.544, 55.9)),
    (-0.836, 0.185, None),
    (-0.409, 0.27, (1.64, 23.3)),
    (-0.698, 0.042, None),
    (0.719, 0.43, (1.544, 55.9)),  # 10
    (0.735, 0.45, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.291, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.72644, -3.3241e-02, 2.1518e-01, -1.6054e+00, 4.0617e+00, -6.0687e+00, 8.5519e-02, -1.818e+00),
    2: (-19.391, -4.8673e-01, 6.0027e-01, -5.2831e-01, -4.1805e+00, 6.6674e+00, -1.2268e-01, 0.0),
    4: (-16.533, -7.1607e-01, -3.83e-01, 1.5618e+00, -3.1631e+00, 9.2935e-01, 7.8495e-02, 0.0),
    5: (-4.0828, -6.8472e-01, 3.2696e-01, 2.5534e-01, -6.7968e-01, -2.3008e+00, 1.0604e+00, 0.0),
    6: (-20.0, -2.1373e-01, -1.6399e-01, -6.9907e-01, 1.7139e+00, 2.8112e+00, -7.9038e+00, 0.0),
    7: (-0.48472, -1.3012e-02, 6.9519e-02, -5.5878e-01, 5.1599e-01, 2.24e+00, -1.7428e+00, 0.0),
    8: (-2.645, -3.2727e-01, -2.3715e-01, 1.2801e+00, -1.8114e+00, 6.8576e-01, 2.0299e+00, -1.129e+00),
    9: (-0.80441, 5.3536e-01, -5.7823e-01, 2.7671e-01, 2.4119e-01, -1.8096e-01, -1.5045e-01, 2.5046e-01),
    10: (-5.2034, -1.685e-01, -1.8525e-02, -8.6422e-03, 4.1878e-02, -8.8413e-03, -2.238e-04, -3.9248e-04),
    11: (-3.7466, -1.427e-01, 2.1072e-02, -1.2835e-02, 1.2592e-02, -8.1759e-03, 2.5449e-03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8780466B2/embodiment-5")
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
