"""US9207435B2/embodiment-9: miniature camera lens, 5 elements, 3.59 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.59 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.283, None),  # 1: stop
    (1.309, 0.499, (1.543, 56.5)),
    (13.624, 0.057, None),
    (11.877, 0.2, (1.639, 23.5)),
    (2.458, 0.439, None),  # 5
    (17.666, 0.321, (1.543, 56.5)),
    (66.553, 0.463, None),
    (9.22, 0.482, (1.543, 56.5)),
    (31.023, 0.13, None),
    (1.829, 0.78, (1.535, 55.7)),  # 10
    (1.159, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.266, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.10326, -1.2596e-02, 1.3045e-01, -4.0347e-01, 5.7896e-01, -2.4633e-01, -1.1079e-01, 0.0),
    3: (-1.0, -3.8565e-02, -1.6302e-01, 1.1726e+00, -2.4398e+00, 2.0984e+00, -7.6606e-01, 0.0),
    4: (-29.871, -1.0704e-01, 1.2686e-01, 7.3452e-01, -2.0235e+00, 1.743e+00, -4.7771e-01, 0.0),
    5: (-5.7016, 1.8888e-02, 2.2849e-01, 2.4296e-03, -3.1513e-02, -4.4074e-01, 7.1968e-01, 0.0),
    6: (-29.475, -1.7826e-01, -1.7585e-01, -1.899e-01, 3.2006e+00, -8.8834e+00, 1.0135e+01, -4.1666e+00),
    7: (-1.0, -1.5665e-01, -3.1134e-02, -8.1771e-01, 2.9803e+00, -4.5556e+00, 3.3077e+00, -9.0858e-01),
    8: (-1.0, 3.1818e-01, -6.855e-01, 7.7158e-01, -5.9404e-01, 2.6623e-01, -6.0931e-02, 5.5365e-03),
    9: (-1.0, 1.555e-01, -1.8486e-01, 1.1344e-01, -5.9042e-02, 2.1119e-02, -4.1353e-03, 3.3115e-04),
    10: (-1.1533, -4.001e-01, 2.5334e-01, -1.0087e-01, 2.6127e-02, -4.1752e-03, 3.7449e-04, -1.4544e-05),
    11: (-4.4655, -1.6513e-01, 1.0858e-01, -5.4899e-02, 1.7648e-02, -3.3489e-03, 3.4147e-04, -1.4322e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9207435B2/embodiment-9")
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
