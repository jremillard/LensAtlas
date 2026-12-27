"""US12541079B2/embodiment-1: miniature camera lens, 3 elements, 1.11 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.11 / 1.43

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.056, None),  # 1: stop
    (0.7975, 0.311, (1.634, 20.4)),
    (103.5225, 0.094, None),
    (INF, 0.234, None),
    (-0.2495, 0.16, (1.634, 20.4)),  # 5
    (-0.1451, 0.031, None),
    (-0.2816, 0.394, (1.616, 23.5)),
    (-10.2137, 0.09, None),
    (INF, 0.15, (1.508, 64.2)),
    (INF, 0.226, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (-1.27632, -3.4143799e-02, 3.1877358e+00, -1.1170837e+02, 1.1354586e+03, -6.1913631e+03, 1.2050764e+04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -5.4555502e-01, -2.2268547e+01, 4.5600249e+02, -6.1688774e+03, 4.5018103e+04, -1.6726253e+05, 2.4954892e+05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-1.08216, -1.8386827e+01, 7.8528843e+02, -1.6355629e+04, 2.2873742e+05, -2.1144982e+06, 1.2637684e+07, -4.6889255e+07, 9.8189215e+07, -8.8678313e+07, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-3.59603, -2.0437147e+01, 5.6783908e+02, -1.0153746e+04, 1.3004677e+05, -1.1329188e+06, 6.6200745e+06, -2.5042119e+07, 5.5622213e+07, -5.501618e+07, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-16.9047, 3.3291869e+01, -1.0403513e+03, 2.4715061e+04, -4.4360356e+05, 5.8606329e+06, -5.6603299e+07, 4.0004043e+08, -2.0692474e+09, 7.7925169e+09, -2.1059928e+10, 3.969019e+10, -4.9423273e+10, 3.6483741e+10, -1.2073867e+10),
    8: (0.0, 5.2566232e-01, -1.4349075e+01, -1.5612009e+02, 9.2605791e+03, -1.609793e+05, 1.6124264e+06, -1.0624055e+07, 4.8419828e+07, -1.5550192e+08, 3.5129371e+08, -5.4630021e+08, 5.5633573e+08, -3.3361278e+08, 8.9182656e+07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12541079B2/embodiment-1")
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
