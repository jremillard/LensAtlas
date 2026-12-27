"""US12429670B2/embodiment-1: wide-angle lens, 5 elements, 0.98 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 0.98 / 1.43

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.5518, 0.582, (1.536, 56.1)),  # 1
    (1.6875, 0.782, None),
    (-43.29, 0.543, (1.634, 20.4)),
    (42.5263, 0.92, None),
    (INF, -0.123, None),  # 5: stop
    (2.7656, 0.6, (1.616, 23.5)),
    (-1.7162, 0.163, None),
    (INF, -0.03, None),
    (3.9515, 0.595, (1.535, 56)),
    (-9.0387, 0.496, None),  # 10
    (4.0828, 0.632, (1.656, 18.4)),
    (2.906, 0.3, None),
    (INF, 0.21, (1.508, 64.2)),
    (INF, 0.142, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 8.3593539e-02, -4.0517384e-02, 1.6444336e-02, -4.7296987e-03, 9.1729307e-04, -1.1247694e-04, 7.8112745e-06, -2.3370966e-07, 0.0),
    2: (-0.224124, -5.2674891e-02, 4.4839812e-02, -1.3656893e-01, 1.6298222e-01, -1.0407518e-01, 3.7141405e-02, -6.2741394e-03, 3.0459573e-04, 0.0),
    3: (-90.0, -1.6362508e-01, 1.9742437e-01, -2.4645234e-02, -8.7120558e-02, 7.5428747e-02, -2.7468011e-02, 3.6002913e-03, 0.0, 0.0),
    4: (90.0, 2.5001246e-02, 8.5029816e-01, -3.7271729e+00, 1.4832224e+01, -3.597892e+01, 5.2335068e+01, -4.0911897e+01, 1.2903331e+01, 0.0),
    6: (7.10145, -7.080632e-03, -5.0409436e-03, 2.7721449e-01, -7.310147e-01, 1.1434521e+00, -9.2252791e-01, 3.1366779e-01, 0.0, 0.0),
    7: (0.0643499, 1.7641708e-01, -3.0068958e-01, 1.7410407e+00, -6.0375063e+00, 1.3030941e+01, -1.4746394e+01, 6.9581802e+00, 0.0, 0.0),
    9: (-2.08031, 1.2485767e-01, -1.1522419e-02, -6.6218933e-01, 3.3835078e+00, -8.5269713e+00, 1.1901496e+01, -8.8791584e+00, 2.7625957e+00, 0.0),
    10: (71.7109, -1.3983631e-01, -1.2621514e-01, 1.9055573e+00, -8.1890036e+00, 2.1940566e+01, -3.7582002e+01, 3.9576424e+01, -2.3474553e+01, 6.0384805e+00),
    11: (-21.3547, -3.8751229e-01, -8.1246782e-01, 3.4895146e+00, -1.1260737e+01, 1.8529167e+01, -1.0106702e+01, -1.0744885e+01, 1.7352937e+01, -6.5500377e+00),
    12: (3.07189, -1.2658722e-01, -2.4192167e-01, 4.5365213e-01, -3.8479703e-01, 1.2145693e-01, 9.3030311e-02, -1.2108118e-01, 5.1252503e-02, -7.8231309e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12429670B2/embodiment-1")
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
