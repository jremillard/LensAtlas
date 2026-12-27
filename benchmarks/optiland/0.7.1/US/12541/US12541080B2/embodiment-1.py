"""US12541080B2/embodiment-1: telephoto lens, 4 elements, 18.32 mm, f/3.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 18.32 / 3.51

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.747, None),  # 1: stop
    (4.3884, 1.583, (1.545, 56.1)),
    (57.8666, 0.398, None),
    (-5.9346, 1.144, (1.614, 25.6)),
    (47.619, 1.71, None),  # 5
    (2.3178, 0.546, (1.66, 20.4)),
    (1.9684, 0.469, None),
    (INF, -0.168, None),
    (3.8882, 0.65, (1.587, 28.3)),
    (6.6288, 6.411, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 5.25, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.303236, 8.0790995e-04, -1.7283105e-04, 3.9300782e-05, -9.4411008e-06, 6.3695345e-07, -6.6884454e-08, 0.0),
    3: (71.5903, 5.1487495e-03, -1.8332147e-03, 6.7699688e-04, -1.4501735e-04, 1.3384844e-05, -5.6258853e-07, 8.4030127e-09),
    4: (-13.711, 4.0849299e-03, -9.7097813e-04, 6.7556157e-04, -1.9732311e-04, 3.0946788e-05, -2.5412272e-06, 8.4154027e-08),
    5: (99.0, -1.1080185e-03, 2.049422e-03, -6.85957e-04, 2.1170037e-04, -4.4543034e-05, 5.9006486e-06, -3.3311415e-07),
    6: (-5.23153, -2.3573376e-03, -7.1725974e-04, -1.7536603e-04, 1.724655e-04, -6.9399239e-05, 1.4503167e-05, -1.0644806e-06),
    7: (-5.58824, -1.7760226e-02, 5.4698675e-03, -3.2419823e-03, 1.5487065e-03, -4.7852166e-04, 8.0078389e-05, -5.1943847e-06),
    9: (1.75261, -5.475533e-02, 2.0958604e-02, -9.3761139e-03, 3.4236992e-03, -9.0540697e-04, 1.3620863e-04, -8.5685714e-06),
    10: (5.59218, -1.2733366e-02, 4.5008092e-03, -1.4389313e-03, 2.9089137e-04, -5.5834487e-05, 7.1099141e-06, -4.113852e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12541080B2/embodiment-1")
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
