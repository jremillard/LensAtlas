"""US11092785B2/embodiment-10: miniature camera lens, 5 elements, 3.76 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 350.0
STOP = 1
EPD = 3.76 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.382, None),  # 1: stop
    (1.244, 0.533, (1.545, 56.1)),
    (4.165, 0.07, None),
    (9.273, 0.18, (1.679, 18.4)),
    (4.273, 0.192, None),  # 5
    (INF, 0.171, None),
    (-6.814, 0.294, (1.679, 18.4)),
    (-7.24, 0.478, None),
    (4.939, 0.288, (1.679, 18.4)),
    (3.462, 0.287, None),  # 10
    (2.292, 0.93, (1.534, 55.9)),
    (1.714, 0.4, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.372, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.21373, -3.427e-02, 1.9688e-01, -9.0994e-01, 2.3767e+00, -3.7398e+00, 3.2287e+00, -1.233e+00, 0.0, 0.0),
    3: (13.589, -1.4565e-01, 2.7161e-01, -6.7397e-01, 1.341e+00, -1.2523e+00, -1.5081e-02, 3.2708e-01, 0.0, 0.0),
    4: (72.382, -1.4115e-01, 4.7794e-01, -4.3805e-01, -2.0002e-01, 1.9935e+00, -3.0536e+00, 1.5015e+00, 0.0, 0.0),
    5: (-12.945, -6.6339e-03, 5.3065e-01, -1.4021e+00, 4.6302e+00, -9.6283e+00, 1.1322e+01, -5.0544e+00, 0.0, 0.0),
    7: (-23.402, -2.9104e-01, 1.0163e+00, -7.492e+00, 2.9041e+01, -6.2175e+01, 6.9087e+01, -3.0855e+01, 0.0, 0.0),
    8: (-87.782, -2.4987e-01, 2.635e-01, -7.1521e-01, 1.4596e-01, 4.0408e+00, -9.827e+00, 1.0202e+01, -4.6348e+00, 6.4236e-01),
    9: (-34.761, -1.9473e-01, 5.9582e-01, -1.7981e+00, 3.3876e+00, -4.5164e+00, 3.9669e+00, -2.1444e+00, 6.4116e-01, -8.029e-02),
    10: (-73.661, -1.899e-01, 4.3754e-01, -6.5777e-01, 5.3423e-01, -2.6806e-01, 8.5084e-02, -1.587e-02, 1.4145e-03, -2.804e-05),
    11: (-3.3695, -4.1502e-01, 3.8315e-01, -2.3415e-01, 9.5093e-02, -2.5115e-02, 4.2559e-03, -4.4653e-04, 2.6435e-05, -6.7625e-07),
    12: (-1.1545, -2.2481e-01, 1.1806e-01, -4.6137e-02, 1.0146e-02, -6.4218e-04, -2.1794e-04, 5.4699e-05, -4.8574e-06, 1.5568e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11092785B2/embodiment-10")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
