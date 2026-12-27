"""US10310229B2/embodiment-3: miniature camera lens, 6 elements, 3.9 mm, f/2.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.9 / 2.19

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.181, 0.2, (1.66, 20.3)),  # 1
    (1.843, 0.411, None),
    (INF, -0.246, None),  # 3: stop
    (1.374, 0.579, (1.544, 55.9)),
    (39.988, 0.05, None),  # 5
    (9.41, 0.227, (1.66, 20.3)),
    (3.956, 0.494, None),
    (11.556, 0.283, (1.66, 20.3)),
    (8.864, 0.341, None),
    (30.724, 0.402, (1.66, 20.3)),  # 10
    (11.547, 0.292, None),
    (1.884, 0.698, (1.534, 55.9)),
    (1.338, 0.32, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.394, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-4.6752, -7.474e-02, -8.8057e-03, -7.8442e-03, 3.0671e-02, -1.9661e-02, 3.609e-03, 0.0),
    2: (-6.3565, -7.558e-02, -4.5378e-02, 5.4041e-02, 7.6744e-03, -3.409e-02, 1.3908e-02, -1.3806e-03),
    4: (-0.96403, -6.2317e-03, 8.1679e-03, 9.8338e-02, -2.6675e-01, 3.502e-01, -2.0417e-01, 0.0),
    5: (-89.985, -9.4747e-02, 2.5199e-01, -6.1879e-01, 1.1176e+00, -1.1336e+00, 4.0313e-01, 0.0),
    6: (-90.0, -1.0662e-01, 3.311e-01, -6.3648e-01, 1.1852e+00, -1.2398e+00, 4.9949e-01, 0.0),
    7: (-6.0405, -6.8761e-03, 1.8932e-01, -2.9261e-01, 6.3779e-01, -7.1336e-01, 3.6515e-01, 0.0),
    8: (-76.687, -1.128e-01, 1.5182e-02, -4.4075e-02, 9.4883e-02, -2.2237e-01, 2.1807e-01, -7.8632e-02),
    9: (15.138, -1.2106e-01, 1.6695e-02, -3.6393e-02, 3.6542e-02, -3.9961e-02, 1.9769e-02, 0.0),
    10: (-35.391, -9.4722e-02, 1.0157e-03, 1.8045e-01, -6.4838e-01, 8.0605e-01, -4.8528e-01, 1.1147e-01),
    11: (-1.0, -2.8291e-01, 4.8173e-01, -5.8808e-01, 4.312e-01, -1.9448e-01, 4.8815e-02, -5.0964e-03),
    12: (-12.076, -2.9688e-01, 2.0718e-01, -9.8703e-02, 3.0931e-02, -5.7899e-03, 5.8617e-04, -2.4859e-05),
    13: (-5.7491, -1.0331e-01, 4.6468e-02, -1.4717e-02, 2.7601e-03, -2.8864e-04, 1.3391e-05, -8.9513e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310229B2/embodiment-3")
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
