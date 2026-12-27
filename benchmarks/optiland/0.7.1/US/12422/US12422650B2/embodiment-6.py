"""US12422650B2/embodiment-6: wide-angle lens, 5 elements, 1.87 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.87 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.5874, 1.15, (1.716, 16.6)),  # 1
    (-1.986, 0.105, None),
    (INF, 0.01, None),  # 3: stop
    (INF, 2.0, (1.947, 18)),
    (INF, 0.1, None),  # 5
    (INF, 0.03, None),
    (2.0229, 0.898, (1.544, 56)),
    (-1.9007, -0.26, None),
    (INF, 0.485, None),
    (-4.5387, 0.465, (1.686, 18.4)),  # 10
    (5.7765, 0.263, None),
    (-1.3844, 0.421, (1.544, 56)),
    (-1.3527, 0.09, None),
    (2.4079, 0.3, (1.686, 18.4)),
    (6.031, 0.34, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.379, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-12.6794, -2.9338701e-01, 6.4049813e-01, -1.2209479e+00, 1.9079473e+00, -2.1794373e+00, 1.5856102e+00, -5.8836567e-01, 6.1836509e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-15.9255, -1.7347126e-01, 1.1986064e-01, 2.5680725e+00, -2.0479736e+01, 8.1519085e+01, -1.8512669e+02, 2.2694787e+02, -1.1638875e+02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.714373, 5.5729178e-02, -2.2239106e-01, 9.586015e-01, -2.3523472e+00, 3.5002904e+00, -3.3324156e+00, 1.9654721e+00, -6.3889005e-01, 8.1994616e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (1.28453, 2.7380355e-01, -1.7583082e+00, 5.7962644e+00, -8.8045343e+00, 5.9692521e+00, -1.1238228e-01, -2.3277576e+00, 1.2944783e+00, -2.2745175e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (11.1424, 5.1410685e-01, -5.521959e+00, 1.7551511e+01, -2.7826148e+01, 2.4292789e+01, -1.3091689e+01, 8.3705459e+00, -7.8038966e+00, 4.4001952e+00, -9.4062826e-01, 0.0, 0.0, 0.0, 0.0),
    11: (20.1929, 6.5874805e-01, -5.6269852e+00, 2.452174e+01, -7.1272606e+01, 1.3857415e+02, -1.7931395e+02, 1.5243635e+02, -8.1659279e+01, 2.499946e+01, -3.3482546e+00, 0.0, 0.0, 0.0, 0.0),
    12: (-38.5249, -2.0545104e+00, 1.5002571e+01, -5.1644065e+01, 1.1766493e+02, -1.9194009e+02, 2.2180052e+02, -1.7385687e+02, 8.6909946e+01, -2.4862126e+01, 3.0894934e+00, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, -1.4872259e+00, 9.324919e+00, -2.8431259e+01, 5.6763715e+01, -4.8080329e+01, -9.7476515e+01, 4.1962942e+02, -7.7317354e+02, 9.2026319e+02, -7.6628641e+02, 4.4759019e+02, -1.7526296e+02, 4.1289768e+01, -4.4192073e+00),
    14: (0.0, 2.9255431e-01, -5.2049272e-01, -3.7992053e+00, 7.1034867e+00, 4.2159297e+00, -2.621107e+01, 3.5570696e+01, -2.4146236e+01, 8.4359213e+00, -1.2043807e+00, 5.093365e-05, 0.0, 0.0, 0.0),
    15: (0.0, 1.7178631e+00, -7.7007219e+00, 1.6239806e+01, -2.2120406e+01, 2.0678353e+01, -1.2928292e+01, 5.0465964e+00, -1.0603828e+00, 5.9556706e-02, 1.6836846e-02, -3.0903581e-03, 2.5584608e-04, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 7, 3: 10, 4: 12, 5: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12422650B2/embodiment-6")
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
