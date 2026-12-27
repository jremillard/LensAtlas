"""US9244256B2/embodiment-1: miniature camera lens, 5 elements, 3.66 mm, f/2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.66 / 2.42

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.507, 0.341, (1.544, 55.9)),  # 1
    (-6.965, -0.05, None),
    (INF, 0.121, None),  # 3: stop
    (1.964, 0.28, (1.64, 23.3)),
    (1.523, 0.321, None),  # 5
    (23.88, 0.643, (1.544, 55.9)),
    (-1.985, 0.609, None),
    (-0.522, 0.38, (1.64, 23.3)),
    (-0.953, 0.05, None),
    (1.574, 1.309, (1.535, 55.7)),  # 10
    (7.239, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.429, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (8.1524, -1.3467e-02, 4.3101e-02, -4.3185e-01, 1.0149e+00, -1.4081e+00, 1.0455e+00, -3.4628e-01),
    2: (8.5779, -3.852e-02, 8.8298e-02, -3.1456e-01, 3.4948e-01, -2.7336e-01, 1.5965e-01, -7.2472e-02),
    4: (-28.393, 2.1285e-01, -8.5325e-01, 2.0688e+00, -3.5806e+00, 3.8362e+00, -2.4556e+00, 7.1244e-01),
    5: (-5.1953, -1.011e-01, 5.4508e-02, -3.174e-02, -1.9497e-01, 3.6094e-01, -3.4603e-01, 1.3726e-01),
    6: (36.454, -1.189e-01, 1.0149e-01, -5.5312e-01, 1.1908e+00, -1.4428e+00, 8.7709e-01, -1.9522e-01),
    7: (-5.9877, -1.9062e-01, 1.12417e-01, -2.7884e-01, 3.1504e-01, -1.3004e-01, -5.1702e-02, 4.2528e-02),
    8: (-1.6142, 1.7147e-01, -6.5728e-01, 1.1997e+00, -1.2222e+00, 7.5747e-01, -2.97e-01, 5.9987e-02),
    9: (-1.5546, 1.3199e-01, -2.7376e-01, 3.3988e-01, -2.0814e-01, 6.1378e-02, -7.0059e-03, 2.2584e-04),
    10: (-1.7722, -1.8411e-01, 1.311e-01, -8.4571e-02, 3.8484e-02, -1.1414e-02, 1.9097e-03, -1.3222e-04),
    11: (-90.0, 3.9435e-02, -4.4486e-02, 1.9939e-02, -5.6401e-03, 9.6859e-04, -9.3191e-05, 3.8984e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9244256B2/embodiment-1")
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
