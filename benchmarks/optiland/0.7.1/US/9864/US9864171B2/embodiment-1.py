"""US9864171B2/embodiment-1: miniature camera lens, 5 elements, 5.88 mm, f/2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.88 / 2.83

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.406, None),  # 1: stop
    (1.515, 0.805, (1.544, 55.9)),
    (43.975, 0.153, None),
    (7.236, 0.2, (1.65, 21.4)),
    (2.401, 0.341, None),  # 5
    (-10.676, 0.511, (1.614, 25.6)),
    (-18.59, 1.114, None),
    (-136.463, 0.493, (1.544, 55.9)),
    (2.941, 0.099, None),
    (13.819, 0.717, (1.65, 21.4)),  # 10
    (-56.425, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.655, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.23032, 8.3582e-03, 4.9845e-03, 9.3883e-03, -5.0066e-03, 4.0587e-03, 0.0, 0.0),
    3: (-90.0, -6.9478e-02, 2.5938e-01, -2.6699e-01, 9.6931e-02, 2.3078e-02, -2.4759e-02, 0.0),
    4: (34.808, -2.7772e-01, 9.5577e-01, -1.3351e+00, 9.5236e-01, -3.8431e-01, 4.0832e-02, 0.0),
    5: (0.47751, -2.4784e-01, 9.4759e-01, -1.2036e+00, 1.044e+00, -4.623e-01, 0.0, 0.0),
    6: (90.0, -1.0322e-01, 1.5156e-01, 2.829e-01, -5.9266e-01, 6.3283e-01, -2.823e-01, 0.0),
    7: (-43.752, -5.7733e-02, 7.7139e-02, 7.0804e-02, -1.3323e-01, 1.253e-01, -4.5965e-02, 0.0),
    8: (-90.0, -1.6636e-01, -5.2862e-02, 6.3041e-02, -9.0266e-03, -5.0982e-03, 1.5696e-03, -5.2792e-05),
    9: (-7.305, -1.3061e-01, 4.0331e-03, 4.2533e-02, -3.0464e-02, 9.984e-03, -1.6077e-03, 9.9073e-05),
    10: (26.985, -1.1325e-01, 9.7554e-02, -4.9033e-02, 1.2453e-02, -2.0728e-03, 2.2281e-04, -1.4322e-05),
    11: (-84.0, -9.4634e-02, 6.2161e-02, -2.2548e-02, 3.7579e-03, -2.7354e-04, -2.6102e-06, 9.7639e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9864171B2/embodiment-1")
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
