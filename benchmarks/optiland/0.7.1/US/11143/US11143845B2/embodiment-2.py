"""US11143845B2/embodiment-2: miniature camera lens, 7 elements, 5.86 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.86 / 2.07

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.68, None),  # 1: stop
    (1.819, 0.902, (1.545, 56.1)),
    (4.45, 0.262, None),
    (66.518, 0.18, (1.642, 22.5)),
    (4.951, 0.175, None),  # 5
    (INF, -0.097, None),
    (3.98, 0.554, (1.544, 56)),
    (-193.05, 0.341, None),
    (103.451, 0.254, (1.688, 18.7)),
    (18.272, 0.375, None),  # 10
    (-71.314, 0.33, (1.566, 37.4)),
    (-225.734, 0.465, None),
    (219.298, 0.779, (1.688, 18.7)),
    (-23.262, 0.562, None),
    (-2.93, 0.295, (1.544, 56)),  # 15
    (49.816, 0.2, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.364, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.23914, -1.3041e-02, 2.9477e-02, -5.2056e-02, 4.8984e-02, -2.6044e-02, 7.1713e-03, -7.8624e-04, 0.0, 0.0),
    3: (5.7812, 5.3905e-05, 7.3305e-03, -2.1398e-02, 2.921e-02, -2.0214e-02, 6.8263e-03, 0.0, 0.0, 0.0),
    4: (-50.085, -2.0992e-02, 3.3092e-02, -3.3359e-02, 2.5448e-02, -4.9259e-03, 0.0, 0.0, 0.0, 0.0),
    5: (-46.988, -1.0905e-02, 6.6636e-02, -1.5752e-01, 2.5737e-01, -2.3378e-01, 1.2273e-01, -2.7277e-02, 0.0, 0.0),
    7: (0.69316, -3.9694e-02, -3.073e-03, 6.3767e-02, -1.1676e-01, 1.006e-01, -3.6905e-02, 4.5503e-03, 0.0, 0.0),
    8: (0.0, -2.649e-02, 3.6699e-03, -1.3889e-02, 1.1002e-02, -9.0059e-03, 2.6289e-03, -4.6653e-05, 0.0, 0.0),
    9: (-90.0, -6.7482e-02, -2.4288e-01, 5.2694e-01, -6.4955e-01, 4.3901e-01, -1.5296e-01, 2.1091e-02, 0.0, 0.0),
    10: (-1.0, -6.2997e-02, -1.3089e-01, 2.1177e-01, -1.862e-01, 9.0766e-02, -2.1146e-02, 1.808e-03, 0.0, 0.0),
    11: (-90.0, 2.7826e-02, -6.5051e-02, 2.9403e-02, -9.1319e-03, 8.3126e-04, 2.1873e-04, -3.3591e-05, 0.0, 0.0),
    12: (-90.0, 1.9247e-02, -2.2506e-02, 9.2455e-03, -2.2794e-03, 3.4668e-04, -2.9031e-05, 9.2801e-07, 0.0, 0.0),
    13: (-90.0, -5.4854e-02, 6.8998e-03, -2.5694e-03, 1.8504e-03, -5.3033e-04, 7.811e-05, -6.4684e-06, 2.8855e-07, -5.4071e-09),
    14: (18.045, -3.7731e-02, 3.7805e-03, -1.8571e-03, 1.4462e-03, -5.2509e-04, 1.0069e-04, -1.0463e-05, 5.5498e-07, -1.1756e-08),
    15: (-1.1227, -3.2055e-02, 1.6656e-02, -3.497e-03, 4.4787e-04, -3.843e-05, 2.36e-06, -1.0649e-07, 3.2036e-09, -4.5877e-11),
    16: (-90.0, -4.2696e-02, 1.8369e-02, -5.0286e-03, 8.6533e-04, -9.88e-05, 7.6279e-06, -3.9536e-07, 1.2715e-08, -1.9024e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11143845B2/embodiment-2")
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
