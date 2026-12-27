"""US9706093B2/embodiment-3: miniature camera lens, 7 elements, 5.05 mm, f/2.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.05 / 2.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.363, 0.708, (1.544, 55.9)),  # 1
    (-117.394, 0.012, None),
    (INF, 0.038, None),  # 3: stop
    (3.623, 0.284, (1.64, 23.3)),
    (1.988, 0.372, None),  # 5
    (7.772, 0.3, (1.64, 23.3)),
    (5.162, 0.1, None),
    (6.938, 0.979, (1.544, 55.9)),
    (-6.758, 0.292, None),
    (-2.872, 0.35, (1.544, 55.9)),  # 10
    (-2.007, 0.157, None),
    (32.019, 0.608, (1.64, 23.3)),
    (10.057, 0.802, None),
    (-82.431, 0.415, (1.544, 55.9)),
    (2.708, 0.5, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.149, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.18639, -1.4547e-03, 1.6567e-03, 8.0908e-04, -3.8861e-03, 3.2553e-03, -8.7053e-04, 0.0),
    2: (-90.0, -1.4382e-02, 4.8845e-02, -5.3153e-02, 2.9707e-02, -7.4228e-03, 2.1968e-04, 0.0),
    4: (-2.8786, -7.678e-02, 1.0913e-01, -1.2654e-01, 9.6527e-02, -4.1316e-02, 7.0858e-03, 0.0),
    5: (-6.3812, 2.7581e-02, -7.9756e-03, 1.3489e-02, -1.3756e-02, 8.2174e-03, -2.1297e-03, 0.0),
    6: (-90.0, -1.1032e-02, -1.1221e-02, 1.5115e-03, -1.0351e-03, -1.2075e-03, 7.424e-04, 0.0),
    7: (-43.704, -2.5343e-02, -3.2159e-03, -1.303e-03, 1.0979e-03, 2.129e-05, 0.0, 0.0),
    8: (-90.0, -1.7664e-02, 1.6171e-03, -4.0991e-04, 2.3042e-03, -4.2535e-04, 0.0, 0.0),
    9: (12.045, -5.906e-02, 3.2915e-02, -1.2662e-02, -9.2391e-03, 1.0898e-02, -4.0396e-03, 5.5861e-04),
    10: (0.65326, -6.5669e-02, 1.7126e-01, -1.3986e-01, 5.5561e-02, -1.0919e-02, 7.9904e-04, 0.0),
    11: (-9.7812, -8.0528e-02, 1.4507e-01, -1.0321e-01, 3.7232e-02, -6.6608e-03, 4.6905e-04, 0.0),
    12: (-89.856, 4.2157e-02, -5.407e-02, 2.0695e-02, -5.261e-03, 5.27e-04, 6.4357e-06, 0.0),
    13: (13.514, 1.2362e-03, -1.7853e-02, 6.0974e-03, -1.2973e-03, 1.5242e-04, -7.0517e-06, 0.0),
    14: (-90.0, -9.3623e-02, 1.7505e-02, -7.6279e-05, -5.3932e-04, 1.1175e-04, -1.0204e-05, 3.6269e-07),
    15: (-5.8292, -6.761e-02, 1.7722e-02, -3.4673e-03, 4.3256e-04, -3.2327e-05, 1.3064e-06, -2.2701e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9706093B2/embodiment-3")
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
