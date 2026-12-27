"""US9851536B2/table-19: miniature camera lens, 7 elements, 6.573 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.573 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.446364908, 1.04, (1.565, 58)),  # 1
    (18.87365407, 0.121, None),
    (INF, 0.0, None),  # 3: stop
    (3.396487656, 0.3, (1.65, 21.4)),
    (3.101036314, 0.471, None),  # 5
    (1111.885105, 0.771, (1.565, 54.5)),
    (-26.78814758, 0.468, None),
    (21.12493198, 1.022, (1.565, 58)),
    (-8.303556039, 0.829, None),
    (-1.857091195, 1.42, (1.65, 21.4)),  # 10
    (-2.531101729, 0.05, None),
    (4.26425423, 1.222, (1.565, 58)),
    (-63.72206001, 0.387, None),
    (-23.65770031, 0.79, (1.65, 21.4)),
    (5.725020915, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.715, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.6397253, 1.025175e-03, 3.415693e-04, -2.962521e-04, 9.802308e-05, -1.674386e-05, 1.465645e-06, -5.229988e-08),
    2: (29.97617, -8.69481e-03, 3.302085e-03, -1.244063e-03, 3.390037e-04, -5.833077e-05, 5.5462e-06, -2.210286e-07),
    4: (-5.914929, -8.340919e-03, -1.258698e-03, -1.161113e-03, 6.982355e-04, -1.577616e-04, 1.67546e-05, -7.061959e-07),
    5: (-1.9449708, -1.113956e-02, -3.166952e-03, 3.628299e-04, 1.591186e-04, -5.487693e-05, 5.980045e-06, -1.960326e-07),
    6: (-51.0, -1.649846e-03, 1.102903e-03, -3.720513e-04, 4.959135e-05, -8.66273e-06, 1.396475e-06, -6.322729e-08),
    7: (49.0, -1.101535e-02, -4.039507e-04, 6.241343e-04, -2.789218e-04, 6.243935e-05, -6.722999e-06, 2.776015e-07),
    8: (-5.17815, -1.191129e-02, -2.494873e-03, 9.33125e-04, -4.023604e-04, 9.060507e-05, -1.06161e-05, 4.736098e-07),
    9: (-29.88377, -9.835062e-03, -1.122282e-03, 1.245332e-04, -5.996834e-05, 1.402146e-05, -1.214827e-06, 2.793602e-08),
    10: (-1.6539364, 2.945936e-02, -7.400431e-03, 2.084361e-03, -4.046282e-04, 5.840699e-05, -4.740857e-06, 1.581652e-07),
    11: (-1.5980761, 7.060393e-03, -2.559604e-04, -2.804894e-05, 2.586716e-05, -3.712356e-06, 2.39187e-07, -5.607171e-09),
    12: (-14.26514, 1.838522e-03, -8.947241e-04, 2.008524e-04, -2.845687e-05, 1.890028e-06, -5.732399e-08, 6.541259e-10),
    13: (-43.69993, -6.822278e-03, 3.41959e-03, -5.633828e-04, 4.282588e-05, -1.737673e-06, 3.700734e-08, -3.242797e-10),
    14: (8.240303, 6.993184e-03, -5.371355e-05, -1.823336e-04, 2.33262e-05, -1.315443e-06, 3.640479e-08, -4.077483e-10),
    15: (-12.21151, 8.517562e-03, -1.823942e-03, 1.65722e-04, -8.391854e-06, 2.409729e-07, -3.661828e-09, 2.277145e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9851536B2/table-19")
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
