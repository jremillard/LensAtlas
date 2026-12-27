"""US8780459B2/embodiment-9: miniature camera lens, 5 elements, 2.9 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.9 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.713, 0.23, (1.53, 55.8)),  # 1
    (2.952, 0.038, None),
    (INF, 0.019, None),  # 3: stop
    (2.462, 0.459, (1.543, 56.5)),
    (-3.268, 0.478, None),  # 5
    (-0.867, 0.243, (1.633, 23.4)),
    (-1.23, 0.185, None),
    (-1.405, 0.514, (1.535, 56.3)),
    (-0.911, 0.05, None),
    (1.254, 0.477, (1.535, 56.3)),  # 10
    (0.753, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.465, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-39.099, 5.332e-02, -5.8767e-01, 6.7203e-01, -4.1654e-01, 7.6373e-02, -5.9675e-02),
    2: (-1.0, -3.6204e-01, -2.6635e-01, 5.2311e-01, -1.9004e-02, -2.5156e-01, 1.1858e-01),
    4: (-1.0, -2.1943e-01, -2.6629e-01, 2.4003e-01, -9.5375e-01, 9.0016e-01, -3.3912e-01),
    5: (-1.0, -1.5939e-01, -3.1484e-01, 1.9911e-01, -7.3185e-01, 3.8147e-01, -1.384e-01),
    6: (-1.8147, -2.4323e-01, -9.2421e-02, 3.5539e-02, 6.6586e-01, -3.5855e-01, 0.0),
    7: (-3.4448, 5.9776e-02, -1.1676e-01, 1.4246e-01, -2.7984e-02, -7.4004e-03, 0.0),
    8: (-9.284, 7.3505e-02, -1.6206e-02, -2.305e-01, 2.6607e-01, -1.2933e-01, 7.0959e-03),
    9: (-2.5735, -1.1832e-01, 1.8923e-01, -1.7673e-01, 7.3415e-02, 8.8533e-03, -7.491e-03),
    10: (-6.9507, -9.4251e-02, 6.2417e-03, 7.709e-03, -1.2332e-03, -1.7613e-04, 3.3811e-05),
    11: (-3.7669, -1.0213e-01, 3.9678e-02, -1.2235e-02, 2.1624e-03, -1.6883e-04, 1.8718e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8780459B2/embodiment-9")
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
