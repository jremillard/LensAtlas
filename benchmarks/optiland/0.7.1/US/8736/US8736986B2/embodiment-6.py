"""US8736986B2/embodiment-6: miniature camera lens, 2 elements, 2.87 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.87 / 3

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.675, 0.499, (1.592, 68.4)),  # 1
    (-100.0, 0.1, None),
    (INF, 0.645, None),  # 3: stop
    (9.398, 1.056, (1.634, 23.8)),
    (4.433, 0.45, None),  # 5
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.457, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-4.8536, -2.9274e-02, -2.1279e-01, -4.299e-01, 6.2622e-01, -1.5695e+00, 2.0042e+00, 0.0),
    2: (50.0, -2.8652e-01, -2.3473e-01, -6.2913e-01, 3.77e+00, -2.9803e+00, -1.2483e-05, 0.0),
    4: (-49.133, -2.7943e-01, -8.1656e-02, -1.1884e+00, 3.103e+00, -4.4078e+00, -4.351e+00, 2.2486e-04),
    5: (-0.29209, -5.4008e-02, -1.0497e-01, 8.6979e-02, -5.4904e-02, 1.5792e-02, -2.6208e-03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8736986B2/embodiment-6")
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
