"""US12468121B2/embodiment-3: wide-angle lens, 6 elements, 2.78 mm, f/1.99. Optiland 0.7.1.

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
EPD = 2.78 / 1.99

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.114, None),  # 1: stop
    (1.9727, 0.404, (1.589, 61.2)),
    (5.1549, 0.048, None),
    (INF, 0.229, None),
    (-5.7711, 0.206, (1.587, 28.3)),  # 5
    (41.4371, -0.049, None),
    (INF, 0.145, None),
    (3.8329, 0.64, (1.544, 56)),
    (-3.0533, 0.366, None),
    (-0.7719, 0.268, (1.713, 12.4)),  # 10
    (-1.307, 0.02, None),
    (2.7197, 0.401, (1.562, 44.6)),
    (-7.2347, 0.02, None),
    (0.7212, 0.291, (1.566, 37.4)),
    (0.6062, 0.7, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.454, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (-3.23957, 3.66252323e-02, -6.02277532e-02, 8.05562405e-02, -1.79297587e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (24.0375, -9.90330486e-02, -1.11452426e-01, -3.70526074e-02, -1.72138552e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-17.7787, -3.23439425e-01, 2.19042142e-01, -7.88403201e-01, 1.40163815e+00, -9.03953664e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-90.0, -4.48857583e-01, 5.33177408e-01, -8.45611638e-01, 1.30455799e+00, -6.92818581e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-90.0, -8.51803492e-02, -9.19942925e-02, 2.011605e-01, -1.51912232e-01, 1.96222922e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-0.48814, -1.0052467e-01, -1.76241771e-02, 3.92572289e-01, -1.06917597e+00, 1.23020978e+00, -6.49665402e-01, 1.26037815e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.01433, -4.76202862e-02, 3.60108414e-02, 1.8064051e+00, -5.78148837e+00, 8.63501561e+00, -7.10581842e+00, 3.35555069e+00, -9.17964924e-01, 1.53182108e-01, -1.63832608e-02, 0.0, 0.0, 0.0, 0.0),
    11: (-0.603735, -4.37930948e-01, 1.08874094e+00, -1.36632001e+00, 1.01518089e+00, -3.9735238e-01, 7.27456429e-02, -4.48403311e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-4.18998, 3.07253203e-02, 1.6671501e-01, -4.54018877e-01, 4.56015281e-01, -2.52381124e-01, 8.14749621e-02, -1.51462915e-02, 1.50600806e-03, -6.43480816e-05, 3.717799e-07, 0.0, 0.0, 0.0, 0.0),
    13: (-90.0, 3.75877209e-01, -3.64280108e-01, 1.69959661e-01, -1.39948136e-01, 1.83210503e-01, -1.49675321e-01, 7.42756225e-02, -2.36340696e-02, 4.88120706e-03, -6.33729067e-04, 4.69814202e-05, -1.51559644e-06, 0.0, 0.0),
    14: (-3.82259, 1.19297819e-01, -7.71658503e-01, 1.30807057e+00, -1.53647149e+00, 1.24739578e+00, -6.93392875e-01, 2.7016002e-01, -7.57148064e-02, 1.5494115e-02, -2.31189869e-03, 2.45894526e-04, -1.76739848e-05, 7.68001582e-07, -1.51893093e-08),
    15: (-2.12127, -2.15569928e-01, 5.05536777e-02, 5.43080768e-02, -9.00745468e-02, 7.75276679e-02, -4.44485606e-02, 1.76331788e-02, -4.89999875e-03, 9.51051487e-04, -1.2622773e-04, 1.09072728e-05, -5.52215156e-07, 1.24112334e-08, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 8, 4: 10, 5: 12, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12468121B2/embodiment-3")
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
