"""US9042037B2/embodiment-7: miniature camera lens, 4 elements, 2.44 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.44 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.025, None),  # 1: stop
    (1.302, 0.511, (1.514, 56.8)),
    (-42.582, 0.182, None),
    (28.501, 0.337, (1.65, 21.4)),
    (46.331, 0.11, None),  # 5
    (-0.98, 0.417, (1.535, 55.7)),
    (-0.731, 0.267, None),
    (2.238, 0.427, (1.544, 55.9)),
    (0.744, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.199, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.8708, 6.9074e-02, -1.7368e-01, -1.0236e+00, 2.1488e+00, -1.8372e+00, -2.3113e+01, 2.1824e+01),
    3: (-42.497, -5.2482e-01, -5.454e-01, -1.4903e-01, 7.0246e-02, 1.3268e+00, 2.1984e+00, -1.1351e+01),
    4: (99.0, -6.0627e-01, -1.5947e+00, -1.6581e-01, 9.3486e+00, -5.2256e+00, 5.4668e-02, -6.4694e+00),
    5: (88.429, 6.328e-01, -2.362e+00, 2.3883e+00, -2.936e-01, -2.0048e+00, 1.206e-01, 3.6269e+00),
    6: (-7.1804, 9.793e-01, -1.1744e+00, -1.7457e+00, 3.7606e+00, -1.6517e+00, 2.7611e-01, 6.8379e-01),
    7: (-3.3189, -3.8452e-02, -3.2346e-01, 5.1661e-01, 1.4152e-01, 4.7071e-01, 1.6668e-01, -5.2467e-01),
    8: (-17.188, -3.9767e-01, -6.6065e-01, 1.2616e+00, -1.1099e+00, 2.5793e-01, 1.4934e-01, -1.2742e-01),
    9: (-4.3482, -3.1026e-01, 1.4933e-01, -2.4221e-03, -7.2878e-02, 4.5754e-02, -1.088e-02, 6.3705e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9042037B2/embodiment-7")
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
