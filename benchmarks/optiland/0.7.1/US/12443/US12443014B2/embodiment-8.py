"""US12443014B2/embodiment-8: telephoto lens, 5 elements, 16.35 mm, f/3.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 16.35 / 3.52

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.6, None),  # 1
    (4.5641, 1.189, (1.562, 44.6)),
    (-27.3147, 0.046, None),
    (14.0163, 0.501, (1.587, 28.3)),
    (3.8689, 0.462, None),  # 5
    (INF, -0.169, None),  # 6: stop
    (10.6582, 0.581, (1.544, 56)),
    (-15.8067, 0.761, None),
    (-1.6331, 0.639, (1.544, 56)),
    (-1.9431, 0.035, None),  # 10
    (9.0375, 0.3, (1.614, 26)),
    (5.1041, -0.05, None),
    (INF, 0.505, None),
    (INF, 16.0, (1.517, 64.2)),
    (INF, 0.5, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.077, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.41804, -7.20144e-04, -7.49168e-04, 3.57614e-04, -7.44131e-05, 6.22386e-06, 0.0, 0.0, 0.0, 0.0),
    3: (78.7205, 8.17355e-03, -3.0693e-03, 5.43223e-04, -5.04612e-05, 5.77998e-06, -3.46619e-07, 0.0, 0.0, 0.0),
    4: (28.5817, -1.68133e-03, 5.47467e-03, -4.89041e-03, 1.53234e-03, -2.16544e-04, 1.14017e-05, 0.0, 0.0, 0.0),
    5: (-0.195043, -7.45314e-03, 6.58445e-03, -4.83361e-03, 8.64039e-04, 1.88722e-04, -8.31655e-05, 8.94421e-06, -6.40945e-07, 9.04587e-08),
    7: (13.2353, 7.44681e-03, -9.44673e-03, 5.33432e-03, -1.88629e-03, 3.64209e-04, -2.88972e-05, 0.0, 0.0, 0.0),
    8: (-84.3834, 1.15713e-03, -2.75345e-03, 3.46997e-03, -2.00466e-03, 5.24527e-04, -5.20184e-05, 0.0, 0.0, 0.0),
    9: (-2.8347, -1.50391e-02, 4.46162e-02, -4.37774e-02, 2.24096e-02, -6.31251e-03, 9.3072e-04, -5.62454e-05, 0.0, 0.0),
    10: (-4.80927, -1.8437e-02, 3.47866e-02, -3.36894e-02, 1.75401e-02, -4.935e-03, 7.07482e-04, -3.97604e-05, 0.0, 0.0),
    11: (12.5347, -6.79128e-02, 2.10742e-02, -1.17494e-02, 7.08065e-03, -2.66715e-03, 5.11713e-04, -3.82939e-05, 0.0, 0.0),
    12: (-24.6666, -6.57569e-02, 3.01357e-02, -1.12324e-02, 3.33832e-03, -7.77377e-04, 1.20373e-04, -8.43522e-06, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12443014B2/embodiment-8")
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
