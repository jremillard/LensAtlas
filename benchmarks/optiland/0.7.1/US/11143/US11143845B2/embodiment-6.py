"""US11143845B2/embodiment-6: miniature camera lens, 7 elements, 6.01 mm, f/2.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.01 / 2.17

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.663, None),  # 1: stop
    (1.783, 0.855, (1.545, 56.1)),
    (4.419, 0.201, None),
    (18.077, 0.28, (1.669, 19.4)),
    (4.554, 0.2, None),  # 5
    (INF, -0.086, None),
    (3.791, 0.491, (1.544, 56)),
    (11.366, 0.334, None),
    (24.336, 0.35, (1.669, 19.4)),
    (15.48, 0.491, None),  # 10
    (17.842, 0.36, (1.544, 56)),
    (-540.577, 0.665, None),
    (-7.368, 0.628, (1.669, 19.4)),
    (-5.492, 0.226, None),
    (-2.369, 0.42, (1.534, 55.9)),  # 15
    (-195.726, 0.2, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.368, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.26661, -1.4485e-02, 3.0765e-02, -6.1227e-02, 6.4607e-02, -3.9617e-02, 1.2821e-02, -1.7325e-03, 0.0, 0.0),
    3: (6.7033, -8.5515e-03, 1.7051e-02, -1.2695e-02, -4.3193e-03, 7.4692e-03, -7.1949e-04, 0.0, 0.0, 0.0),
    4: (-64.093, -1.7048e-02, 7.7196e-02, -9.0768e-02, 5.5449e-02, -1.0609e-02, 0.0, 0.0, 0.0, 0.0),
    5: (-23.985, -3.9683e-02, 2.1158e-01, -3.9762e-01, 5.2658e-01, -4.4316e-01, 2.2269e-01, -4.8072e-02, 0.0, 0.0),
    7: (0.0, -7.7236e-02, 7.6444e-02, -2.9681e-02, -5.5395e-02, 8.0424e-02, -3.4088e-02, 4.6415e-03, 0.0, 0.0),
    8: (0.0, -5.17e-02, 2.1093e-02, -2.3338e-02, 6.1051e-03, -2.1541e-03, 1.0299e-03, -1.891e-05, 0.0, 0.0),
    9: (10.0, -8.5416e-02, -1.0352e-01, 2.7852e-01, -3.999e-01, 2.8924e-01, -1.0695e-01, 1.5673e-02, 0.0, 0.0),
    10: (-1.0, -8.2802e-02, -2.5245e-02, 6.9736e-02, -7.3054e-02, 3.5702e-02, -7.4772e-03, 5.3977e-04, 0.0, 0.0),
    11: (-1.0, -2.8256e-02, -6.999e-02, 5.5931e-02, -2.4048e-02, 4.6874e-03, -2.7132e-04, -8.879e-06, 0.0, 0.0),
    12: (-90.0, 6.7872e-03, -6.179e-02, 4.1375e-02, -1.3054e-02, 2.1997e-03, -1.8916e-04, 6.3559e-06, 0.0, 0.0),
    13: (-1.0, -1.6746e-02, -1.3126e-02, -2.0153e-03, 3.3602e-03, -9.0162e-04, 1.1377e-04, -7.5626e-06, 2.4703e-07, -2.9086e-09),
    14: (-9.4803, -4.424e-03, -2.1858e-02, 7.6534e-03, -1.1905e-03, 4.5729e-05, 1.7525e-05, -3.1648e-06, 2.0921e-07, -5.0004e-09),
    15: (-2.2495, 1.3011e-03, -9.9536e-03, 5.978e-03, -1.476e-03, 2.0528e-04, -1.7431e-05, 8.9875e-07, -2.586e-08, 3.1743e-10),
    16: (-55.382, -2.8102e-02, 1.2782e-02, -4.1977e-03, 8.699e-04, -1.1749e-04, 1.0302e-05, -5.6464e-07, 1.7599e-08, -2.3828e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11143845B2/embodiment-6")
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
