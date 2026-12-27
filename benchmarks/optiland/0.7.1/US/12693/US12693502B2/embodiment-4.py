"""US12693502B2/embodiment-4: miniature camera lens, 8 elements, 5.38 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 5.38 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (18.2318, 0.9, (1.603, 60.6)),  # 1
    (4.6007, 2.471, None),
    (5.1606, 2.445, (1.729, 54.7)),
    (-38.4639, 0.352, None),
    (INF, -0.1, None),  # 5
    (6.0067, 0.428, (1.544, 56)),
    (5.517, 0.273, None),
    (INF, 0.306, None),  # 8: stop
    (29.4699, 0.4, (1.639, 23.5)),
    (3.8969, 0.033, None),  # 10
    (4.2819, 1.326, (1.544, 56)),
    (-5.257, 1.118, None),
    (40.5669, 0.616, (1.639, 23.5)),
    (14.045, 0.26, None),
    (3.2936, 0.704, (1.566, 37.4)),  # 15
    (4.5323, 1.078, None),
    (4.0072, 0.55, (1.639, 23.5)),
    (2.2163, 0.45, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.373, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    6: (0.0, -1.0669759e-02, 8.0357415e-04, -1.0090333e-03, 5.7630622e-04, -1.6252355e-04, 1.6873574e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -1.3427907e-02, -8.8155482e-04, 4.339675e-05, 3.3148954e-04, -2.8640469e-04, 5.8168932e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -3.094609e-02, 1.3554085e-02, -1.4181091e-02, 1.1017697e-02, -5.6998185e-03, 1.6290083e-03, -1.9998659e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (2.52953, -5.3201855e-02, 2.4882599e-02, -1.6265009e-02, 7.3566613e-03, -2.2237678e-03, 3.8722242e-04, -3.0690988e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-22.9088, 7.8969979e-03, -4.2152514e-04, -1.9846726e-03, 1.2482637e-03, -3.7358746e-04, 5.8861403e-05, -3.8944811e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-1.0, -8.1543619e-03, 1.532388e-04, -4.3078272e-04, 2.2363063e-04, -6.3042665e-05, 7.8697669e-06, -1.0291361e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, -9.8646978e-03, -3.6922196e-03, 1.5452125e-03, -3.0821001e-04, -1.2026082e-04, 7.7251348e-05, -1.7338375e-05, 1.8339854e-06, -7.4916466e-08, 0.0, 0.0, 0.0, 0.0),
    14: (17.8346, -1.2350205e-02, -1.1633817e-02, 7.975766e-03, -3.0073077e-03, 6.9894991e-04, -1.0214886e-04, 9.1733742e-06, -4.5764195e-07, 9.5702524e-09, 0.0, 0.0, 0.0, 0.0),
    15: (-0.193931, -4.7337405e-03, -1.0158445e-02, 4.2516834e-03, -1.5631719e-03, 4.9931118e-04, -1.2325766e-04, 2.1329099e-05, -2.4337498e-06, 1.7247073e-07, -6.8349075e-09, 1.1524962e-10, 0.0, 0.0),
    16: (-1.50296, 6.9491181e-03, -1.1151053e-03, -2.7498109e-03, 1.4557549e-03, -3.8798291e-04, 6.4892873e-05, -7.1884227e-06, 5.2761764e-07, -2.4664871e-08, 6.6413625e-10, -7.827984e-12, 0.0, 0.0),
    17: (-32.6743, -1.1233044e-02, -2.5682445e-02, 1.9179313e-02, -7.6683481e-03, 1.9744326e-03, -3.4219281e-04, 4.0608448e-05, -3.3039253e-06, 1.8122046e-07, -6.4072423e-09, 1.3191035e-10, -1.2017836e-12, 0.0),
    18: (-0.832737, -7.7084755e-02, 1.7266792e-02, -3.119985e-03, 4.5418562e-04, -6.949966e-05, 1.1734455e-05, -1.6562992e-06, 1.6562678e-07, -1.121491e-08, 5.0276565e-10, -1.4305116e-11, 2.3414465e-13, -1.6800641e-15),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12693502B2/embodiment-4")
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
