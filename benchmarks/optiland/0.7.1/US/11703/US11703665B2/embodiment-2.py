"""US11703665B2/embodiment-2: wide-angle lens, 6 elements, 3.58 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.58 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.004, 0.343, (1.555, 57.9)),  # 1
    (-10.8154, -0.008, None),
    (INF, 0.178, None),  # 3: stop
    (-5.3815, 0.369, (1.555, 57.9)),
    (-7.0355, -0.098, None),  # 5
    (INF, 0.217, None),
    (6.3176, 0.386, (1.679, 18.4)),
    (6.8689, 0.737, None),
    (-3.7527, 0.833, (1.542, 62.9)),
    (-1.2761, 0.02, None),  # 10
    (3.094, 0.35, (1.701, 14.8)),
    (2.1658, 0.635, None),
    (1.6033, 0.35, (1.587, 28.3)),
    (0.9724, 0.685, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.297, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    1: (-0.594856, -5.0591974e-02, 1.1252131e-02, -1.2542233e-01, 2.4224786e-01, -2.6741268e-01, 1.6091637e-01, -3.7569171e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, -1.6864678e-02, -1.7619988e-01, 1.3428494e+00, -6.5383815e+00, 1.9942033e+01, -3.8877462e+01, 4.8476044e+01, -3.7329038e+01, 1.6151932e+01, -2.9979194e+00, 0.0, 0.0),
    4: (-90.0, 1.3063794e-03, 8.7880312e-02, -1.6441237e-01, 2.2365116e-01, -1.2881513e-01, 5.204448e-03, 2.8055994e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-43.6553, -1.2115294e-01, 1.1541821e-01, -3.0720079e-01, 7.6199815e-01, -1.4652812e+00, 1.8246447e+00, -1.2636009e+00, 3.7292342e-01, 0.0, 0.0, 0.0, 0.0),
    7: (28.1986, -2.4329943e-01, 9.9608456e-02, -4.1476691e-01, 1.0355251e+00, -1.7997599e+00, 1.9463717e+00, -1.178023e+00, 2.9998536e-01, 0.0, 0.0, 0.0, 0.0),
    8: (15.7004, -9.5531624e-02, -2.5330478e-02, 2.3960536e-02, -1.3703782e-02, 8.3605676e-03, -6.9265447e-03, 2.5846628e-03, -3.2746537e-04, 0.0, 0.0, 0.0, 0.0),
    9: (-4.15242, -2.443659e-02, 1.0919412e-01, -1.8465669e-01, 1.9227719e-01, -1.3175725e-01, 5.8935238e-02, -1.63574e-02, 2.4830276e-03, -1.4910938e-04, 0.0, 0.0, 0.0),
    10: (-2.19884, 6.6145889e-02, -1.8247795e-01, 2.5701359e-01, -2.7554402e-01, 2.2012767e-01, -1.2455818e-01, 4.8054781e-02, -1.1928854e-02, 1.7049548e-03, -1.0575833e-04, 0.0, 0.0),
    11: (-7.46166, 1.035817e-01, -8.4361135e-02, 3.6479345e-02, -1.4849464e-02, 5.8256392e-03, -1.9403679e-03, 5.0786993e-04, -9.6523977e-05, 1.1032267e-05, -4.2171402e-07, -3.7571305e-08, 3.1147297e-09),
    12: (-14.8934, 1.3192119e-01, -9.0130826e-02, 3.0388466e-02, -8.8121313e-03, 3.0702511e-03, -1.0410259e-03, 2.5829885e-04, -4.3119477e-05, 4.7281638e-06, -3.2723184e-07, 1.2960423e-08, -2.2359385e-10),
    13: (-1.0262, -2.130529e-01, 1.2475324e-02, 7.4588991e-02, -6.3696529e-02, 2.740296e-02, -7.2420867e-03, 1.2561637e-03, -1.4634134e-04, 1.1379435e-05, -5.6771605e-07, 1.6460239e-08, -2.1109563e-10),
    14: (-1.01364, -3.4280241e-01, 1.7617448e-01, -6.6046981e-02, 1.6638495e-02, -2.7735578e-03, 3.0110444e-04, -1.9679247e-05, 5.0548849e-07, 2.8791104e-08, -3.0930327e-09, 1.1127321e-10, -1.5173066e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11703665B2/embodiment-2")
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
