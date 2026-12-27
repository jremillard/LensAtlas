"""US11137577B2/embodiment-1: miniature camera lens, 6 elements, 6.8 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.8 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.7, None),  # 1: stop
    (1.696, 1.133, (1.54, 58)),
    (-130.063, 0.261, None),
    (-332.076, 0.2, (1.642, 22.5)),
    (2.776, 0.458, None),  # 5
    (6.77, 0.2, (1.669, 19.4)),
    (8.717, 1.58, None),
    (-9.368, 0.25, (1.544, 56)),
    (4.189, 0.108, None),
    (27.676, 0.829, (1.66, 20.4)),  # 10
    (-79.378, 0.091, None),
    (-4.076, 0.28, (1.534, 55.9)),
    (-4.038, 0.25, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.238, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.24942, 2.8035e-03, 9.835e-03, -8.5876e-03, 4.9456e-03, -6.9802e-04, 0.0, 0.0),
    3: (83.504, 2.0019e-02, 9.8555e-03, -1.909e-02, 2.2702e-02, -1.23e-02, 1.8813e-03, 0.0),
    4: (90.0, -6.1286e-02, 1.536e-01, -8.8005e-02, -5.6092e-04, 1.7272e-02, -7.7709e-03, 0.0),
    5: (-8.3643, -5.0447e-02, 1.9246e-01, -4.6118e-02, -1.3465e-02, 4.3161e-03, 0.0, 0.0),
    6: (-12.709, -2.7423e-02, 2.6515e-02, 2.7672e-01, -3.2772e-01, 1.5836e-01, -3.6731e-02, 0.0),
    7: (45.691, -9.9328e-03, 1.5324e-01, -1.6564e-01, 3.2547e-01, -2.8605e-01, 7.5719e-02, 0.0),
    8: (22.511, -8.2428e-02, -8.1297e-02, 1.5482e-01, -1.1569e-01, 4.6748e-02, -9.9014e-03, 8.6168e-04),
    9: (-2.1677, -1.5163e-01, 9.271e-02, -2.622e-02, -9.572e-03, 8.2057e-03, -1.9264e-03, 1.5306e-04),
    10: (32.822, -1.6266e-01, 2.1993e-01, -1.5979e-01, 6.2489e-02, -1.3349e-02, 1.4692e-03, -6.5202e-05),
    11: (0.82451, -1.8722e-01, 1.5278e-01, -7.0335e-02, 1.7268e-02, -2.1812e-03, 1.2647e-04, -2.312e-06),
    12: (-0.25647, -5.4336e-02, 6.4174e-02, -3.0595e-02, 6.5602e-03, -6.2518e-04, 2.0811e-05, 0.0),
    13: (0.49648, 1.0431e-02, -1.7921e-03, 3.008e-04, -1.7243e-04, 3.137e-05, -1.4818e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11137577B2/embodiment-1")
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
