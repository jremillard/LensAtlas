"""US8670189B2/embodiment-6: miniature camera lens, 4 elements, 2.9 mm, f/2.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.9 / 2.58

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.016, None),  # 1: stop
    (1.60264, 0.506, (1.544, 55.9)),
    (-6.4247, 0.437, None),
    (-1.1606, 0.352, (1.65, 21.4)),
    (-3.7, 0.234, None),  # 5
    (1.74196, 0.451, (1.535, 56.3)),
    (-3.5714, 0.229, None),
    (1.76133, 0.282, (1.544, 55.9)),
    (0.8484, 0.5, None),
    (INF, 0.3, (1.516, 64.1)),  # 10
    (INF, 0.361, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.01514, -4.79225e-02, -1.45656e-02, -1.55471e+00, 4.67042e+00, -7.15703e+00, 0.0, 0.0),
    3: (-1.0, -2.83843e-01, -7.45977e-02, -1.04824e+00, 2.98407e+00, -3.34234e+00, 0.0, 0.0),
    4: (-0.000440021, -4.2571e-01, 3.72018e-01, 1.75835e+00, 4.61533e-01, -3.9688e+00, -1.3139e+00, 4.39877e+00),
    5: (11.5822, -6.17189e-01, 9.04431e-01, -4.41385e-02, 1.65044e-01, 1.13925e-01, -2.41253e-01, -1.38808e-01),
    6: (-8.6895, -1.15411e-01, 8.87996e-02, -5.53432e-02, -1.76363e-02, 1.08432e-02, 1.04334e-02, -4.51965e-03),
    7: (-20.0, 3.22431e-01, -2.50108e-01, 5.25556e-02, 4.99744e-03, -2.69277e-03, -1.23635e-03, 4.72854e-04),
    8: (-19.5743, -2.00623e-01, 1.42096e-01, -2.53854e-02, -1.5269e-02, -4.33976e-04, 8.6929e-04, 3.13089e-04),
    9: (-4.86793, -2.11368e-01, 1.22779e-01, -4.63015e-02, 5.25005e-03, 1.22053e-03, -9.72234e-04, 1.9488e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8670189B2/embodiment-6")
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
