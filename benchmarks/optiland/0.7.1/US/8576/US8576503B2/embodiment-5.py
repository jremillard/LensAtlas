"""US8576503B2/embodiment-5: miniature camera lens, 4 elements, 3.26 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.26 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.173, None),  # 1: stop
    (1.11095, 0.559, (1.53, 55.8)),
    (4.7619, 0.159, None),
    (-21.2766, 0.274, (1.634, 23.8)),
    (3.9395, 0.518, None),  # 5
    (-1.24035, 0.348, (1.583, 30.2)),
    (-2.47935, 0.05, None),
    (0.98555, 0.866, (1.53, 55.8)),
    (1.51387, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.44, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.571015, 5.6488e-02, 1.92404e-01, -1.78988e-01, -9.7772e-02, 2.45215e-08, 0.0),
    3: (24.4971, -4.94792e-03, -8.28671e-01, 1.46467e+00, -3.5217e+00, -1.90835e-07, 0.0),
    4: (-1.0, -1.46219e-01, -1.0921e+00, 1.65675e+00, -4.08563e+00, 9.14555e-08, 0.0),
    5: (6.1122, 6.12581e-02, -6.30114e-01, 1.06303e+00, -8.49763e-01, 8.22213e-01, 0.0),
    6: (-14.8592, -2.49725e-02, -2.24217e-01, 1.79194e-01, -8.99877e-03, -2.85774e-01, 0.0),
    7: (3.435, -2.968e-01, 4.80275e-01, -3.21904e-01, 7.28975e-02, 2.69903e-02, -5.0649e-05),
    8: (-8.25452, -2.21896e-01, 1.40494e-01, -3.72843e-02, 3.81633e-03, 1.72255e-04, 3.92919e-06),
    9: (-2.21152, -1.88384e-01, 8.34276e-02, -2.68082e-02, 5.2335e-03, -4.42651e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8576503B2/embodiment-5")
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
