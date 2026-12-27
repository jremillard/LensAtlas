"""US10935760B2/embodiment-10: miniature camera lens, 7 elements, 5.17 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.17 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.866, 0.815, (1.545, 56.1)),  # 1
    (59.306, 0.074, None),
    (-17.193, 0.3, (1.66, 20.4)),
    (326.607, 0.015, None),
    (INF, 0.207, None),  # 5: stop
    (-22.245, 0.15, (1.66, 20.4)),
    (7.336, 0.258, None),
    (12.746, 0.35, (1.614, 26)),
    (11.072, 0.15, None),
    (6.407, 0.248, (1.614, 26)),  # 10
    (14.254, 0.591, None),
    (9.264, 1.236, (1.544, 56)),
    (13.151, 0.382, None),
    (32.316, 0.501, (1.534, 55.9)),
    (2.849, 0.35, None),  # 15
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.177, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.47394, 8.287e-03, 2.9265e-03, 3.8547e-05, -2.3813e-03, 2.2708e-03, -9.7065e-04, 0.0, 0.0, 0.0),
    2: (90.0, 5.957e-03, -4.0396e-03, 1.9225e-03, -4.6077e-04, 2.9828e-06, 0.0, 0.0, 0.0, 0.0),
    3: (77.578, 1.5241e-02, 9.9047e-03, -1.848e-02, 3.2793e-02, -2.3295e-02, 6.9121e-03, 0.0, 0.0, 0.0),
    4: (-90.0, 2.2362e-03, 1.1253e-02, 7.2672e-04, -6.763e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-55.749, -1.0182e-02, 4.1973e-02, -3.9344e-02, 1.2568e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-71.713, 2.8723e-02, 3.4845e-02, -4.7935e-02, 3.7229e-02, -2.2406e-02, 8.7868e-03, 0.0, 0.0, 0.0),
    8: (59.345, -7.766e-02, 6.0336e-02, -1.887e-01, 2.3843e-01, -1.8335e-01, 5.6788e-02, 0.0, 0.0, 0.0),
    9: (13.668, -1.3256e-01, 1.1629e-01, -1.8371e-01, 1.3824e-01, -6.5182e-02, 1.5413e-02, 0.0, 0.0, 0.0),
    10: (-27.724, -1.5243e-01, 1.4934e-01, -9.6662e-02, 2.5527e-02, 3.035e-03, -2.0653e-03, 0.0, 0.0, 0.0),
    11: (-2.3751, -1.1819e-01, 9.4006e-02, -3.3007e-02, 8.3388e-03, -2.7457e-03, 6.7593e-04, -6.8913e-05, 0.0, 0.0),
    12: (-31.259, -5.8466e-02, 2.2325e-02, -2.0923e-02, 1.3543e-02, -5.7407e-03, 1.5013e-03, -2.2967e-04, 1.8786e-05, -6.3377e-07),
    13: (-61.736, -4.5933e-02, 2.2362e-02, -1.1562e-02, 4.1002e-03, -9.7575e-04, 1.5808e-04, -1.7106e-05, 1.0949e-06, -3.0296e-08),
    14: (90.0, -1.6226e-01, 7.3333e-02, -2.3175e-02, 5.9489e-03, -1.1183e-03, 1.3813e-04, -1.0416e-05, 4.335e-07, -7.6354e-09),
    15: (-13.696, -7.4736e-02, 3.3276e-02, -1.2834e-02, 3.5979e-03, -6.7635e-04, 8.2022e-05, -6.1211e-06, 2.5428e-07, -4.4815e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10935760B2/embodiment-10")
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
