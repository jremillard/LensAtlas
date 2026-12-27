"""US12032138B2/embodiment-4: miniature camera lens, 5 elements, 1.664 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.664 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.212692544, 0.295, (1.671, 19.23)),  # 1
    (-2.353218186, 0.407, None),
    (INF, 0.038, None),  # 3: stop
    (150.0, 0.404, (1.535, 55.69)),
    (-1.624568567, 0.086, None),  # 5
    (-2.259492398, 0.23, (1.671, 19.23)),
    (-5.911900359, 0.092, None),
    (-1.292681798, 0.742, (1.535, 55.69)),
    (-0.518274011, 0.025, None),
    (0.762733139, 0.251, (1.635, 23.96)),  # 10
    (0.419817663, 0.475, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.546, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-99.04746, 9.31932e-02, 9.407081e-02, -6.119221e-01, 1.313805e+00, -1.585812e+00, 1.159302e+00, -5.02559e-01, 1.176021e-01, -1.12923e-02),
    2: (-38.22945, 2.682417e-01, -8.230468e-01, 1.822652e+00, -2.527034e+00, 2.11444e+00, -9.604714e-01, 1.807222e-01, 0.0, 0.0),
    4: (1366.238, -5.444894e-02, 1.435463e+01, -9.75089e+02, 2.799283e+04, -4.475629e+05, 4.235984e+06, -2.357026e+07, 7.113321e+07, -8.974005e+07),
    5: (-5.206487, -8.857149e-01, -8.639828e+00, 1.604646e+02, -1.454415e+03, 7.035148e+03, -1.735077e+04, 1.665416e+04, 0.0, 0.0),
    6: (7.068748, -1.560177e+00, 5.772382e+00, -1.554759e+02, 2.379977e+03, -2.046906e+04, 1.045674e+05, -3.116139e+05, 4.982839e+05, -3.29823e+05),
    7: (49.24171, -2.435795e-01, -6.064707e-01, 3.85807e-01, 9.017278e+00, -4.456068e+01, 9.104281e+01, -6.290348e+01, 0.0, 0.0),
    8: (-16.86189, 1.778832e-01, -3.515511e-01, 1.583195e-01, -1.992396e+00, 4.616882e+00, -3.893792e+00, 1.482932e+00, 0.0, 0.0),
    9: (-3.276269, -5.88574e-01, 1.023994e+00, -2.053317e+00, 4.15374e+00, -4.13055e+00, 1.579145e+00, -9.584068e-02, 0.0, 0.0),
    10: (-4.186216, -1.356016e-01, -1.830063e-01, 5.416513e-01, -7.14484e-01, 5.570054e-01, -2.691661e-01, 7.922823e-02, -1.294565e-02, 8.945482e-04),
    11: (-3.608826, -1.693301e-01, 4.099324e-02, 7.749907e-02, -1.297364e-01, 9.431543e-02, -3.971671e-02, 1.003563e-02, -1.426665e-03, 8.896422e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12032138B2/embodiment-4")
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
