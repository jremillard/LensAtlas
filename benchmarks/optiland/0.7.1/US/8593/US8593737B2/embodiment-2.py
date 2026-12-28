"""US8593737B2/embodiment-2: miniature camera lens, 5 elements, 6.03 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.03 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.16811, 0.859, (1.64, 23.3)),  # 1
    (2.41242, 0.364, None),
    (INF, 0.214, None),  # 3: stop
    (16.446, 0.986, (1.544, 55.9)),
    (-3.3815, 1.059, None),  # 5
    (-3.5145, 1.008, (1.544, 55.9)),
    (-2.08088, 0.463, None),
    (-0.82974, 0.911, (1.64, 23.3)),
    (-1.88536, 0.05, None),
    (2.48805, 1.835, (1.544, 55.9)),  # 10
    (100.0, 1.7, None),
    (INF, 0.3, (1.516, 64.1)),
    (INF, 1.745, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.368955, -1.11117e-03, -5.58797e-04, 4.30973e-04, 2.92763e-05, 0.0, 0.0),
    2: (2.91966, -1.84047e-02, -2.48909e-02, 2.09675e-02, -1.38501e-02, 0.0, 0.0),
    4: (-51.7295, -1.83752e-02, -1.05604e-02, 6.57801e-03, -2.72368e-04, -5.56801e-04, 0.0),
    5: (1.0, -2.44173e-02, -3.58852e-03, 2.85837e-04, -2.5713e-04, -2.20935e-06, 7.0619e-05),
    6: (1.0, -1.69985e-02, -6.23922e-04, -5.26599e-04, 2.6038e-04, 0.0, 0.0),
    7: (-0.201092, -3.55014e-03, -1.32961e-03, 1.80508e-04, -2.76032e-05, 0.0, 0.0),
    8: (-1.85204, -4.04515e-02, 9.97271e-03, -8.03283e-04, 0.0, 0.0, 0.0),
    9: (-0.982221, 1.2064e-02, -1.12264e-03, 2.01653e-04, 9.03066e-06, -3.64227e-06, 1.61756e-07),
    10: (-7.46359, -1.03691e-03, 2.77277e-04, -1.73485e-04, 1.94778e-05, -9.55273e-07, 0.0),
    11: (1.0, 9.2706e-04, -4.3223e-04, -4.30777e-05, 6.32881e-06, -2.80552e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8593737B2/embodiment-2")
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
