"""US9383556B2/embodiment-5: miniature camera lens, 4 elements, 5.39 mm, f/2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.39 / 2.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.247, None),  # 1: stop
    (1.793, 0.802, (1.544, 55.9)),
    (12.694, 0.441, None),
    (-1.727, 0.654, (1.65, 21.5)),
    (-2.609, 0.223, None),  # 5
    (-3.009, 0.474, (1.514, 56.8)),
    (-1.941, 1.432, None),
    (-2.511, 0.4, (1.535, 55.7)),
    (-7.435, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.736, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.49663, 2.3265e-02, -1.0216e-02, 3.799e-02, -4.3756e-02, 2.4369e-02, -5.7362e-03, 0.0),
    3: (-90.0, 6.1346e-03, -2.5845e-02, 2.3079e-02, -2.6499e-02, 4.3648e-03, 0.0, 0.0),
    4: (-0.94734, 2.7577e-04, 4.5001e-02, -1.2782e-01, 1.3894e-01, -5.3883e-02, 0.0, 0.0),
    5: (-32.63, -1.4485e-01, 3.0085e-01, -3.3148e-01, 2.1182e-01, -6.7546e-02, 1.0981e-02, 0.0),
    6: (1.2246, 4.544e-02, -2.6595e-02, 6.8031e-02, -7.9894e-02, 2.9612e-02, -2.351e-03, 0.0),
    7: (-14.26, -1.7018e-01, 2.0725e-01, -1.574e-01, 9.1873e-02, -4.0515e-02, 1.0484e-02, -1.1102e-03),
    8: (-0.90956, 3.747e-02, -3.4606e-03, -1.6441e-03, 2.0051e-04, 3.6204e-05, -3.9025e-06, 0.0),
    9: (-90.0, -2.3454e-03, 2.9832e-03, -1.5971e-03, -3.7747e-05, 1.0269e-04, -1.8484e-05, 1.1126e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9383556B2/embodiment-5")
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
