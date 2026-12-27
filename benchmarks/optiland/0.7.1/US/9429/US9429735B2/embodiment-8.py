"""US9429735B2/embodiment-8: miniature camera lens, 4 elements, 7.3 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.3 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.334, None),  # 1: stop
    (4.563, 1.4, (1.544, 55.9)),
    (-8.326, 0.468, None),
    (-8.952, 2.887, (1.583, 30.2)),
    (2.642, 0.276, None),  # 5
    (3.849, 2.5, (1.544, 55.9)),
    (-1.359, 0.07, None),
    (-41.972, 0.812, (1.535, 55.7)),
    (1.362, 1.0, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 1.001, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.51165, -7.689e-04, -4.0815e-04, -5.4608e-04, 2.201e-04, -8.1965e-05, 0.0),
    3: (11.038, -1.0119e-02, -2.0683e-04, -1.1568e-04, -2.0757e-04, 3.2044e-05, 0.0),
    4: (0.0, -2.2753e-02, 1.5305e-03, -6.1073e-04, 9.9583e-05, -8.6097e-05, 2.7721e-05),
    5: (-2.442, -1.4741e-02, -7.817e-04, 1.2752e-03, -3.7267e-04, 4.9137e-05, -2.0988e-06),
    6: (-1.0, -8.21e-03, -3.6385e-03, 8.192e-04, 4.6765e-05, -2.3011e-05, 1.6689e-06),
    7: (-4.5448, -1.9688e-02, 3.4531e-03, -6.3921e-04, 9.0889e-05, 6.9484e-06, -1.606e-06),
    8: (99.0, -2.3209e-02, -5.208e-03, 2.9124e-03, -4.1361e-04, 1.686e-05, 0.0),
    9: (-6.3815, -3.4322e-02, 5.481e-03, -5.8763e-04, 4.2409e-05, -1.9443e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9429735B2/embodiment-8")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
