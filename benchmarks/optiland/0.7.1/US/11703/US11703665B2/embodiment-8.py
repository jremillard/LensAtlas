"""US11703665B2/embodiment-8: wide-angle lens, 6 elements, 3.54 mm, f/2.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.54 / 2.02

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.5136, 0.387, (1.545, 56.1)),  # 1
    (6.9086, 0.086, None),
    (INF, 0.3, None),  # 3: stop
    (-5.2854, 0.339, (1.544, 56)),
    (-3.3273, -0.187, None),  # 5
    (INF, 0.248, None),
    (8.124, 0.312, (1.679, 18.4)),
    (8.5411, 0.585, None),
    (-2.3907, 1.277, (1.544, 56)),
    (-1.1319, 0.02, None),  # 10
    (4.5462, 0.613, (1.679, 18.4)),
    (17.9499, 0.206, None),
    (-4.9416, 0.359, (1.642, 22.5)),
    (1.8644, 0.68, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.305, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (2.42383, -2.7186616e-02, -1.9062246e-02, 7.9961189e-03, -2.9586952e-02, 1.0212179e-02, 0.0, 0.0, 0.0, 0.0),
    2: (19.6117, -2.3104672e-02, -2.5458988e-02, 1.5863374e-02, -4.1956783e-02, 2.8114726e-02, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -2.8583275e-02, -1.7746053e-02, -1.2308112e-01, 2.17968e-01, -1.8491106e-01, 9.4921083e-04, 0.0, 0.0, 0.0),
    5: (2.13246, -2.7215181e-01, 4.2249722e-01, -5.7895064e-01, 3.4220174e-01, -2.2355471e-02, -8.1022143e-02, 0.0, 0.0, 0.0),
    7: (0.0, -3.2492298e-01, 3.5225964e-01, -4.871838e-01, 3.8556923e-01, -1.2981684e-01, -7.5130722e-02, 5.6474764e-02, 0.0, 0.0),
    8: (38.3277, -9.7315359e-02, -6.9031795e-02, 2.2236072e-01, -3.5940341e-01, 3.4956499e-01, -2.0848347e-01, 6.9263467e-02, -9.6224415e-03, 0.0),
    9: (-1.80591, -1.1192556e-04, -8.0507579e-02, 1.3604608e-01, -1.7860628e-01, 1.5507021e-01, -7.9125993e-02, 2.1802334e-02, -2.4950218e-03, 0.0),
    10: (-1.39518, -2.2288523e-02, 5.7935387e-02, -9.5218643e-02, 6.9092712e-02, -2.7353369e-02, 5.56592e-03, -4.0525265e-04, -9.1471466e-06, 0.0),
    11: (-90.0, -7.6774678e-04, -1.4708994e-02, 1.4249779e-02, -6.6462442e-03, 1.5814916e-03, -1.8878027e-04, 6.8289635e-06, 6.3933138e-07, -4.9384757e-08),
    12: (-63.6694, -5.5333123e-02, 6.4215021e-02, -3.024636e-02, 8.0471581e-03, -1.3422511e-03, 1.4319716e-04, -9.4903685e-06, 3.5540466e-07, -5.7338826e-09),
    13: (-90.0, 4.1575559e-02, -2.205788e-02, 6.2438283e-03, -1.0557725e-03, 1.1307449e-04, -7.7219137e-06, 3.2467753e-07, -7.6306398e-09, 7.6453288e-11),
    14: (-1.11977, -5.5736546e-02, 4.1377139e-03, 1.2799646e-03, -4.8127925e-04, 7.5271685e-05, -6.501933e-06, 3.1946822e-07, -8.3499004e-09, 9.0070752e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11703665B2/embodiment-8")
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
