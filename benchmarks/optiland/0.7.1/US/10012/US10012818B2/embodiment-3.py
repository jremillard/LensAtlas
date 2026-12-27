"""US10012818B2/embodiment-3: miniature camera lens, 7 elements, 9.542 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 9.542 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.104147377, 1.336, (1.544, 55.96)),  # 1
    (15.622364683, 0.267, None),
    (INF, 0.413, None),  # 3: stop
    (7.665506654, 0.544, (1.642, 22.46)),
    (4.405854639, 0.378, None),  # 5
    (28.453614833, 1.152, (1.544, 55.96)),
    (-17.187673706, 0.239, None),
    (25.997815228, 0.767, (1.544, 55.96)),
    (-13.02256386, 1.346, None),
    (-2.188960006, 0.48, (1.642, 22.46)),  # 10
    (-2.728742559, 0.1, None),
    (6.153858294, 1.437, (1.544, 55.96)),
    (-30.578758933, 1.186, None),
    (-5.516601616, 0.999, (1.544, 55.96)),
    (9.402581104, 0.319, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.3, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-6.320465, 6.540633e-03, -6.878638e-04, 2.217056e-04, -4.906789e-05, 7.027203e-06, -4.921844e-07, 1.293595e-08),
    2: (-7.071514, -3.199187e-03, 1.017535e-03, -8.329709e-05, -4.98443e-05, 2.340639e-05, -3.840192e-06, 2.187629e-07),
    4: (-89.63062, 1.771793e-03, -1.043763e-02, 5.498795e-03, -1.703906e-03, 3.134497e-04, -3.14065e-05, 1.268023e-06),
    5: (-2.783589, -1.580738e-02, 1.873857e-03, 3.261954e-05, -9.252691e-05, 1.968927e-05, -1.919488e-06, 7.281188e-08),
    6: (14.0652, -1.741872e-04, -3.296496e-04, -1.383917e-04, 5.912531e-05, -1.795628e-05, 2.505865e-06, -1.148801e-07),
    7: (31.81022, -5.066754e-03, -1.003043e-03, 7.262546e-04, -2.586721e-04, 4.72901e-05, -4.487069e-06, 1.783503e-07),
    8: (46.47859, -4.967124e-03, -2.399539e-03, 1.285366e-03, -3.644369e-04, 5.74016e-05, -4.629492e-06, 1.464345e-07),
    9: (-0.2836523, 5.664298e-04, -2.957877e-03, 1.149905e-03, -2.763832e-04, 3.870621e-05, -2.796574e-06, 7.868362e-08),
    10: (-1.070456, 4.474536e-02, -1.809674e-02, 4.836477e-03, -8.642346e-04, 9.32764e-05, -5.383584e-06, 1.263823e-07),
    11: (-0.691063, 2.955264e-02, -1.013711e-02, 2.413616e-03, -3.803644e-04, 3.608458e-05, -1.830807e-06, 3.81904e-08),
    12: (-5.462879, -1.277041e-02, 3.052247e-03, -5.090715e-04, 4.917476e-05, -3.244573e-06, 1.290029e-07, -2.16584e-09),
    13: (15.79837, -6.590015e-03, 2.444965e-03, -3.347221e-04, 2.167518e-05, -7.313165e-07, 1.26046e-08, -8.942e-11),
    14: (-0.02591611, -5.095592e-03, 1.520962e-03, -1.839544e-04, 1.337382e-05, -5.52862e-07, 1.203952e-08, -1.0748e-10),
    15: (-0.02941058, -5.63865e-03, 4.531216e-04, -3.479308e-05, 1.753144e-06, -5.236742e-08, 8.3518e-10, -5.52e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10012818B2/embodiment-3")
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
