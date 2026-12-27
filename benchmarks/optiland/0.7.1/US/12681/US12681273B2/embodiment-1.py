"""US12681273B2/embodiment-1: wide-angle lens, 8 elements, 2.41 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 2.41 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (19.0369, 0.65, (1.804, 46.6)),  # 1
    (2.1909, 1.242, None),
    (12.9771, 0.921, (1.697, 16.3)),
    (11.8547, 0.29, None),
    (INF, 0.195, None),  # 5
    (10.2839, 1.159, (1.697, 16.3)),
    (18.1338, 0.47, None),
    (INF, 0.103, None),  # 8: stop
    (-13.7402, 1.331, (1.8, 42.3)),
    (-3.0299, 0.741, None),  # 10
    (INF, 0.0, None),
    (6.05, 2.065, (1.545, 56)),
    (-1.8769, 0.031, (1.485, 53.2)),
    (-1.9949, 1.107, (1.671, 19.5)),
    (-15.6216, 1.299, None),  # 15
    (5.0167, 1.175, (1.545, 56)),
    (7.533, 0.113, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 1.097, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (17.2063, 9.518214e-03, -1.685389e-03, 1.49028e-04, -6.529954e-06, 1.191177e-07, 0.0, 0.0),
    2: (-0.239384, 7.870326e-03, 3.487993e-04, 3.217619e-05, -3.186748e-04, 4.939074e-05, 0.0, 0.0),
    3: (-90.0, 1.855057e-02, -4.772298e-04, -5.524841e-04, -1.457332e-03, 6.381356e-04, -9.840051e-05, 5.436988e-06),
    4: (43.9433, 5.70735e-02, -9.42448e-06, 9.852934e-04, -7.734002e-03, 4.209621e-03, -9.21916e-04, 8.471362e-05),
    6: (-10.5981, 4.889434e-02, -4.526117e-03, 6.99633e-04, -1.388261e-03, 9.522269e-04, -3.132345e-04, 4.724602e-05),
    7: (-3.77142, 2.430059e-02, -2.205769e-03, 1.113688e-02, -1.653383e-02, 1.540276e-02, -7.500534e-03, 1.471097e-03),
    9: (84.6354, 1.917889e-03, -3.992214e-04, 3.960487e-04, -1.639978e-05, -1.784331e-18, 0.0, 0.0),
    10: (0.35274, -3.133831e-03, 8.482998e-05, -3.839696e-04, 1.446533e-04, -5.034497e-05, 0.0, 0.0),
    12: (-4.64173, -8.280954e-05, 2.795368e-04, 8.401154e-05, -5.182059e-05, 3.095619e-05, -1.114069e-05, 1.251314e-06),
    13: (-0.733955, 1.24149e-01, -2.256069e-01, 2.100122e-01, -1.144294e-01, 3.665269e-02, -6.323851e-03, 4.514509e-04),
    14: (-0.527036, 3.142037e-02, -6.210857e-02, 6.654564e-02, -3.791621e-02, 1.21781e-02, -2.078747e-03, 1.473012e-04),
    15: (-28.305, -1.526877e-02, 6.898878e-03, -1.702348e-03, 2.801656e-04, -3.342216e-05, 2.983805e-06, -1.270003e-07),
    16: (-24.3882, -1.382237e-02, -5.473e-03, 2.823813e-03, -5.867681e-04, 6.523298e-05, -3.622161e-06, 7.725145e-08),
    17: (-11.4681, -1.76024e-02, 9.218012e-04, 4.475012e-04, -1.451907e-04, 1.809851e-05, -1.071479e-06, 2.662427e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12681273B2/embodiment-1")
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
