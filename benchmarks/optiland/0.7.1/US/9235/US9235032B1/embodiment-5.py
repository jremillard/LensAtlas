"""US9235032B1/embodiment-5: miniature camera lens, 6 elements, 4.14 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.14 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.235, None),  # 1: stop
    (1.809, 0.839, (1.544, 55.9)),
    (-6.537, 0.05, None),
    (-42.785, 0.26, (1.65, 21.4)),
    (3.354, 0.342, None),  # 5
    (-73.766, 0.829, (1.53, 55.8)),
    (-14.593, 0.175, None),
    (-2.414, 0.511, (1.535, 55.7)),
    (-1.222, 0.05, None),
    (7.824, 0.26, (1.64, 23.3)),  # 10
    (4.253, 0.272, None),
    (-118.835, 0.723, (1.535, 55.7)),
    (1.841, 0.453, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.147, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-3.5488, 7.1989e-02, -2.2511e-02, 5.807e-03, -3.4771e-03, 2.1132e-04, -5.9268e-03, 0.0, 0.0),
    3: (-4.0444, 2.0567e-02, 5.1585e-02, -1.7113e-01, 7.784e-02, -4.4298e-03, 0.0, 0.0, 0.0),
    4: (-10.0, -6.8854e-03, 2.0938e-01, -5.3921e-01, 7.73e-01, -8.0819e-01, 4.9786e-01, -1.2e-01, 0.0),
    5: (-15.0, 2.3723e-03, 1.434e-01, -1.9159e-01, 1.2043e-01, 2.0081e-02, -8.1147e-02, 4.12e-02, 0.0),
    6: (3.0, -9.808e-02, 1.9041e-02, -4.3038e-02, 5.1752e-02, -4.3521e-02, 1.5859e-02, 0.0, 0.0),
    7: (1.4378, -9.4281e-02, 1.6818e-02, -2.0597e-02, 9.1846e-03, 1.5838e-04, 3.7573e-05, 0.0, 0.0),
    8: (1.8025, -2.3069e-02, 7.7788e-03, 2.9716e-02, -6.6924e-03, -5.315e-04, 2.2012e-05, 0.0, 0.0),
    9: (-0.69551, 1.0915e-01, -8.9607e-02, 8.6633e-02, -2.7585e-02, 2.4277e-03, -5.4067e-06, 0.0, 0.0),
    10: (1.098, -4.1464e-02, -1.7316e-03, -1.7038e-03, -7.4289e-05, -3.614e-05, -1.0373e-05, 0.0, 0.0),
    11: (-100.0, -2.1031e-02, -6.65e-03, 8.2902e-04, -1.4987e-04, -1.9954e-05, 5.3636e-06, 0.0, 0.0),
    12: (-10.0, -1.382e-01, 7.7711e-02, -3.9099e-02, 1.3964e-02, -2.7409e-03, 2.5547e-04, -9.2079e-06, 0.0),
    13: (-5.5046, -8.1066e-02, 4.507e-02, -1.9842e-02, 6.0424e-03, -1.2223e-03, 1.5356e-04, -1.0726e-05, 3.1458e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9235032B1/embodiment-5")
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
