"""US12591115B2/embodiment-4: miniature camera lens, 5 elements, 2.56 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 450.0
STOP = 1
EPD = 2.56 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.125, None),  # 1: stop
    (1.35485, 0.441, (1.545, 56.1)),
    (3.9175, 0.215, None),
    (INF, 0.121, None),
    (-13.7801, 0.307, (1.705, 14)),  # 5
    (10.3604, 0.009, None),
    (INF, 0.065, None),
    (-6.4442, 0.531, (1.566, 37.4)),
    (-6.0861, 0.075, None),
    (1.96997, 0.3, (1.544, 56)),  # 10
    (5.8497, 0.179, None),
    (0.6548, 0.322, (1.534, 56)),
    (0.55046, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.39, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (0.0, -1.5604839e-02, 2.45960098e-01, -1.6041149e+00, 1.77534268e+01, -1.37783324e+02, 5.46491164e+02, -1.0465391e+03, 7.74748644e+02, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, 3.16904679e-01, -8.31825323e+00, 1.13251619e+02, -9.32283491e+02, 4.82023279e+03, -1.5831272e+04, 3.21425477e+04, -3.68725993e+04, 1.83108323e+04, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 2.12976878e-02, -3.63659686e+00, 2.48574846e+01, -1.03371042e+02, 2.48255849e+02, -3.25954612e+02, 1.83149536e+02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -3.63901361e-02, 3.99291235e-01, -7.24389371e+00, 3.46651234e+01, -8.08815206e+01, 9.886776e+01, -6.01142638e+01, 1.41658351e+01, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, 4.26871596e-02, 8.19925026e-01, -8.99077073e+00, 4.02002682e+01, -9.38956226e+01, 1.25304172e+02, -9.6868064e+01, 4.08897662e+01, -7.47007218e+00, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 1.75793254e-01, -4.34694747e+00, 1.83746224e+01, -4.83481876e+01, 8.6643271e+01, -1.05221887e+02, 8.51234351e+01, -4.38530974e+01, 1.29673027e+01, -1.66910353e+00, 0.0, 0.0, 0.0),
    10: (0.0, 7.75880939e-01, -2.98606822e+00, 8.12668503e+00, -1.81731629e+01, 2.86991731e+01, -3.08360674e+01, 2.25204911e+01, -1.11794984e+01, 3.73092393e+00, -8.1097616e-01, 1.07088197e-01, -7.35560044e-03, 1.68772158e-04),
    11: (0.0, -4.26600312e-02, 3.94227658e+00, -1.50297494e+01, 2.92835382e+01, -3.65309329e+01, 3.13958181e+01, -1.91421873e+01, 8.34538901e+00, -2.5809531e+00, 5.52144076e-01, -7.75925294e-02, 6.43719425e-03, -2.38720587e-04),
    12: (-1.02729, -1.48911527e+00, 2.37046316e+00, -3.79741841e+00, 4.66332864e+00, -4.01902957e+00, 2.49855612e+00, -1.16318069e+00, 4.12338309e-01, -1.09997768e-01, 2.12376749e-02, -2.77392662e-03, 2.17505488e-04, -7.68921306e-06),
    13: (-1.00007, -1.49943433e+00, 2.18586831e+00, -2.86974734e+00, 2.95233684e+00, -2.24918253e+00, 1.24235395e+00, -4.90369352e-01, 1.36038762e-01, -2.58533497e-02, 3.21501039e-03, -2.39148291e-04, 8.63552398e-06, -6.59848379e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 8, 4: 10, 5: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12591115B2/embodiment-4")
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
