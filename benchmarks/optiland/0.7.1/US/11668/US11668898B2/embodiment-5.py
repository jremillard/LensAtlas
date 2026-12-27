"""US11668898B2/embodiment-5: wide-angle lens, 5 elements, 3.17 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.17 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.12, None),  # 1: stop
    (1.771, 0.471, (1.545, 56.1)),
    (7.651, 0.041, None),
    (INF, 0.222, None),
    (-19.528, 0.439, (1.544, 56)),  # 5
    (-2.718, 0.13, None),
    (-1.384, 0.312, (1.669, 19.5)),
    (-3.82, 0.221, None),
    (1.543, 0.47, (1.566, 37.4)),
    (2.531, 0.307, None),  # 10
    (1.206, 0.598, (1.544, 56)),
    (0.889, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.319, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (1.043, -8.2875e-02, 1.8449e-01, -1.1666e+00, 2.7635e+00, -3.5755e+00, 1.5269e+00, 0.0, 0.0, 0.0),
    3: (-82.178, -1.1609e-01, 7.862e-02, -1.0651e+00, 2.3038e+00, -2.9928e+00, 1.5259e+00, 0.0, 0.0, 0.0),
    5: (90.0, -1.3911e-01, -4.4293e-01, 1.1504e+00, -3.1015e+00, 3.3104e+00, -1.0638e+00, 0.0, 0.0, 0.0),
    6: (-59.775, -5.3669e-01, 4.5487e-01, -5.4229e-01, 7.1698e-01, -6.2318e-01, 1.6791e-01, 0.0, 0.0, 0.0),
    7: (-1.5584, -3.4321e-01, -6.8192e-02, 1.6737e+00, -2.5706e+00, 1.6437e+00, -4.6547e-01, 4.5857e-02, 0.0, 0.0),
    8: (1.96, -4.3131e-01, 5.2598e-01, -2.6034e-01, 1.1234e-01, -1.2091e-01, 8.8967e-02, -1.4529e-02, 0.0, 0.0),
    9: (-19.695, 2.2401e-01, -6.0383e-01, 1.0607e+00, -1.4469e+00, 1.2888e+00, -7.1641e-01, 2.3624e-01, -4.1773e-02, 3.0243e-03),
    10: (-90.0, 4.6367e-02, 2.6253e-01, -6.1048e-01, 5.711e-01, -3.0651e-01, 9.9917e-02, -1.9302e-02, 2.0148e-03, -8.7071e-05),
    11: (-10.703, -3.453e-01, 3.1209e-01, -1.6294e-01, 4.6307e-03, 3.6748e-02, -1.784e-02, 3.843e-03, -4.0515e-04, 1.6958e-05),
    12: (-5.1616, -1.6423e-01, 1.2396e-01, -7.3084e-02, 2.7579e-02, -6.6814e-03, 1.0679e-03, -1.123e-04, 7.1505e-06, -2.0731e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11668898B2/embodiment-5")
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
