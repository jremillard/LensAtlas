"""US11703665B2/embodiment-6: wide-angle lens, 6 elements, 3.43 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.43 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.1079, 0.375, (1.545, 56.1)),  # 1
    (4.5611, 0.101, None),
    (INF, 0.217, None),  # 3: stop
    (-4.9323, 0.409, (1.544, 56)),
    (-1.8741, -0.258, None),  # 5
    (INF, 0.294, None),
    (-15.8555, 0.319, (1.686, 18.4)),
    (14.2287, 0.606, None),
    (-1.9458, 1.112, (1.544, 56)),
    (-0.9985, 0.03, None),  # 10
    (5.7171, 0.402, (1.669, 19.5)),
    (-7.9657, 0.168, None),
    (-4.2016, 0.4, (1.639, 23.5)),
    (1.3979, 0.68, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.32, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (2.36126, -3.5168152e-02, -3.5122003e-02, 1.1964864e-02, -6.9180701e-02, 1.5868482e-02, 0.0, 0.0, 0.0, 0.0),
    2: (9.18904, -2.9381519e-02, -2.4029055e-02, -7.3850101e-02, 1.0817813e-02, 4.0306338e-02, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -4.5409104e-02, -2.1908442e-02, -2.9286953e-01, 8.2531552e-01, -1.3853427e+00, 8.3291386e-01, 0.0, 0.0, 0.0),
    5: (-0.170191, -1.5835639e-01, 3.9498274e-01, -1.1820148e+00, 1.7287679e+00, -1.411661e+00, 4.4165527e-01, 0.0, 0.0, 0.0),
    7: (0.0, -2.615e-01, 4.0190506e-01, -1.286594e+00, 2.3381998e+00, -2.7820039e+00, 1.8782494e+00, -5.7854662e-01, 0.0, 0.0),
    8: (-7.14819, -1.2839751e-01, 4.568258e-02, -7.5385936e-02, 4.7584384e-02, 7.2224769e-03, -3.2428961e-02, 1.9349009e-02, -3.4954107e-03, 0.0),
    9: (-1.65617, -2.7021632e-02, 8.4245757e-03, -6.6455465e-02, 1.3582698e-01, -1.6251664e-01, 1.0588641e-01, -3.3128428e-02, 3.924557e-03, 0.0),
    10: (-1.46088, 2.6701385e-02, -4.9520296e-02, 3.4443749e-02, -3.3729718e-02, 2.6286259e-02, -1.2831198e-02, 3.3770731e-03, -3.4831112e-04, 0.0),
    11: (-41.153, -3.1663496e-02, 6.9929785e-02, -4.7609262e-02, 6.8825638e-03, 5.7183296e-03, -3.4708937e-03, 8.3333011e-04, -9.4809598e-05, 4.1997583e-06),
    12: (-1.04547, 1.0661732e-01, -5.0080244e-03, -4.97264e-02, 3.3885986e-02, -1.1644428e-02, 2.3632386e-03, -2.8341805e-04, 1.8533172e-05, -5.094989e-07),
    13: (-90.0, 1.6112318e-01, -1.765288e-01, 8.3590077e-02, -2.2554106e-02, 3.7819318e-03, -4.0252026e-04, 2.6529351e-05, -9.8996174e-07, 1.6020232e-08),
    14: (-1.29451, -1.2838154e-01, 3.2477588e-02, -3.8402572e-03, -1.1754403e-04, 1.0788245e-04, -1.6225346e-05, 1.2243291e-06, -4.7802034e-08, 7.6676267e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11703665B2/embodiment-6")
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
