"""US9753254B2/embodiment-3: miniature camera lens, 4 elements, 6.63 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.63 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.309, 0.926, (1.544, 55.9)),  # 1
    (-7.83, 0.05, None),
    (INF, 0.368, None),  # 3: stop
    (-1.502, 0.25, (1.639, 23.5)),
    (-3.965, 0.942, None),  # 5
    (4.728, 0.514, (1.639, 23.5)),
    (19.153, 2.096, None),
    (4.691, 0.316, (1.544, 55.9)),
    (2.308, 0.4, None),
    (INF, 0.5, (1.517, 64.2)),  # 10
    (INF, 0.537, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-2.3189, 2.1314e-02, 1.4089e-03, -5.2481e-03, 4.0521e-03, -1.2868e-03, 0.0),
    2: (-17.629, 1.0936e-02, -6.7941e-03, 7.633e-03, -6.2883e-03, 1.2659e-03, 0.0),
    4: (-0.54266, 3.5072e-01, -3.5741e-01, 3.3818e-01, -2.1239e-01, 5.9411e-02, 0.0),
    5: (-52.645, 1.7018e-01, -1.367e-01, 8.1185e-02, -2.6833e-02, -7.4235e-03, 7.2199e-03),
    6: (-7.3677, -4.3495e-02, -1.0826e-02, -2.3447e-03, -1.046e-03, -1.9758e-04, -5.4218e-04),
    7: (-90.0, -4.2313e-02, -5.0548e-03, -2.5175e-03, 3.9793e-04, -4.454e-04, 6.5017e-05),
    8: (-90.0, -1.0346e-01, -7.1745e-03, 9.182e-03, -2.3043e-03, 3.6738e-04, -1.7376e-05),
    9: (-14.795, -6.9766e-02, 2.5313e-05, 3.9498e-03, -8.3433e-04, 9.2321e-05, -4.2897e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9753254B2/embodiment-3")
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
