"""US9588318B2/embodiment-9: miniature camera lens, 6 elements, 4.74 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.74 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.293, None),  # 1: stop
    (1.702, 0.545, (1.544, 55.9)),
    (56.015, 0.042, None),
    (8.354, 0.244, (1.639, 23.5)),
    (2.717, 0.408, None),  # 5
    (-14.143, 0.578, (1.544, 55.9)),
    (-9.405, 0.364, None),
    (42.947, 0.28, (1.639, 23.5)),
    (87.224, 0.284, None),
    (5.168, 0.365, (1.544, 55.9)),  # 10
    (4.713, 0.402, None),
    (2.875, 0.977, (1.544, 55.9)),
    (1.742, 0.5, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.381, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (0.46754, -1.5553e-02, 7.0787e-02, -3.0187e-01, 6.8049e-01, -8.8599e-01, 6.1012e-01, -1.7748e-01, 0.0),
    3: (-89.924, -9.3454e-02, 2.8211e-01, -4.2109e-01, 2.8502e-01, 3.5005e-02, -1.7112e-01, 6.1725e-02, 0.0),
    4: (-20.345, -1.4551e-01, 3.8825e-01, -5.6211e-01, 4.4814e-01, -3.8413e-02, -1.9522e-01, 9.0608e-02, 0.0),
    5: (-17.61, 4.3283e-02, 4.8441e-02, -5.4627e-02, 7.7807e-02, -5.8146e-02, 5.993e-02, -2.6765e-02, 0.0),
    6: (-6.6863, -6.4504e-02, 5.3038e-02, -2.2807e-01, 5.0455e-01, -6.4242e-01, 4.4687e-01, -1.193e-01, 0.0),
    7: (5.0, -5.9517e-02, 5.8016e-02, -1.1397e-01, 1.2344e-01, -7.9113e-02, 2.9489e-02, -3.8134e-03, 0.0),
    8: (-7.1002, -6.2386e-02, 6.7408e-02, -8.7726e-02, 6.6806e-02, -2.8761e-02, 3.3485e-03, 1.7946e-03, -5.0382e-04),
    9: (-9.9999, 1.3891e-02, -1.0258e-01, 1.1176e-01, -6.6659e-02, 2.2986e-02, -4.2368e-03, 3.1904e-04, 0.0),
    10: (-12.399, 1.6645e-01, -2.1949e-01, 1.3299e-01, -5.3145e-02, 1.2373e-02, -1.4627e-03, 6.7748e-05, 0.0),
    11: (-86.018, 1.3513e-01, -1.2537e-01, 5.5151e-02, -1.6057e-02, 2.9569e-03, -3.012e-04, 1.2769e-05, 0.0),
    12: (-1.2713, -1.7952e-01, 6.1721e-02, -1.1833e-02, 1.4351e-03, -1.107e-04, 5.0269e-06, -1.0318e-07, 0.0),
    13: (-4.9474, -7.5551e-02, 2.5464e-02, -6.6955e-03, 1.1465e-03, -1.1697e-04, 6.4115e-06, -1.4442e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9588318B2/embodiment-9")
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
