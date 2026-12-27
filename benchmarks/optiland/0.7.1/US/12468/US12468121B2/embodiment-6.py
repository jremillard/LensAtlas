"""US12468121B2/embodiment-6: wide-angle lens, 6 elements, 2.41 mm, f/2.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 2.41 / 2.18

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.053, None),  # 1: stop
    (2.362, 0.286, (1.545, 56.1)),
    (4.7426, 0.046, None),
    (INF, 0.118, None),
    (63.1827, 0.239, (1.686, 18.4)),  # 5
    (6.1616, -0.02, None),
    (INF, 0.086, None),
    (3.1616, 0.731, (1.544, 56)),
    (-2.0193, 0.261, None),
    (-0.6735, 0.255, (1.686, 18.4)),  # 10
    (-1.332, 0.02, None),
    (2.6238, 0.314, (1.562, 44.6)),
    (-2.126, 0.02, None),
    (0.7736, 0.28, (1.562, 44.6)),
    (0.5761, 0.7, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.519, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (-8.95093, 2.85148844e-02, -1.69343931e-01, 1.64226998e-01, -4.07072073e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-25.8129, -1.62187296e-01, -5.27945133e-03, -6.64399618e-01, 1.97613997e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -3.05929079e-01, -9.69315248e-02, 2.81389642e-01, -6.19836332e-01, -3.9420577e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-81.529, -3.94268297e-01, 3.004853e-01, -3.29824775e-01, 8.91261841e-01, -8.40953385e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-70.1904, -1.81586394e-02, -4.43019281e-01, 1.07077649e+00, -1.10274617e+00, 3.68175297e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.438527, -2.26246674e-01, 3.31320172e-01, -5.28313467e-02, -1.28346348e+00, 2.2280014e+00, -1.45999867e+00, 3.41990929e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.06665, 5.93833546e-02, -1.46045686e+00, 1.01324518e+01, -3.34641706e+01, 6.66137928e+01, -8.5637179e+01, 7.29492847e+01, -4.01790385e+01, 1.29800802e+01, -1.86311375e+00, 0.0, 0.0, 0.0, 0.0),
    11: (-0.632826, -3.38382615e-01, 5.31588671e-01, -4.4554161e-01, 2.28903043e-01, 1.75399166e-02, -5.42430778e-02, 1.20578145e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-3.89321, -3.09213436e-02, 7.51426602e-01, -1.77704174e+00, 2.05514246e+00, -1.4520575e+00, 6.61308693e-01, -1.97444724e-01, 3.79986693e-02, -4.33118784e-03, 2.22962597e-04, 0.0, 0.0, 0.0, 0.0),
    13: (-84.2817, -8.79385627e-02, 1.97738747e+00, -4.95720346e+00, 6.53823602e+00, -5.55829404e+00, 3.24951996e+00, -1.33201552e+00, 3.81353944e-01, -7.45062745e-02, 9.44642987e-03, -6.99301814e-04, 2.29083789e-05, 0.0, 0.0),
    14: (-3.19955, 1.37384718e-01, -8.16710025e-01, 1.14055864e+00, -1.10314286e+00, 6.48004968e-01, -1.07234128e-01, -1.27159564e-01, 1.07824433e-01, -4.23995519e-02, 1.0155411e-02, -1.55906009e-03, 1.50549548e-04, -8.36032518e-06, 2.04175908e-07),
    15: (-1.87833, -1.09652448e-01, -3.56827558e-01, 6.92708872e-01, -7.03804191e-01, 4.85086577e-01, -2.3934742e-01, 8.55551316e-02, -2.21093558e-02, 4.07807441e-03, -5.22271837e-04, 4.40354519e-05, -2.19399785e-06, 4.88510693e-08, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 8, 4: 10, 5: 12, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12468121B2/embodiment-6")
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
