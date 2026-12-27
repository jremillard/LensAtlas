"""US11194126B2/embodiment-6: wide-angle lens, 5 elements, 1.14 mm, f/1.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.14 / 1.77

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.048, None),  # 1: stop
    (-4.356, 0.387, (1.634, 20.4)),
    (-7.013, 0.042, None),
    (1.002, 0.274, (1.634, 20.4)),
    (-1.878, 0.173, None),  # 5
    (-0.311, 0.3, (1.634, 20.4)),
    (-0.298, 0.03, None),
    (-0.416, 0.6, (1.634, 20.4)),
    (-0.602, 0.03, None),
    (6.629, 0.644, (1.634, 20.4)),  # 10
    (4.349, 0.531, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-66.286, -6.6146e-01, 2.859e-01, -2.477e+01, 3.9796e+01, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (85.105, -4.7728e+00, 1.298e+01, -3.4354e+01, 5.7651e+01, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (1.1924, -3.5176e+00, -5.0153e+00, 6.3931e+01, -6.4942e+02, 2.4086e+03, -2.7434e+03, 0.0, 0.0, 0.0),
    5: (-13.753, 1.6431e+00, -1.5554e+01, 3.7706e+01, -4.0759e+01, 2.0889e+01, -4.1286e+00, 0.0, 0.0, 0.0),
    6: (-1.986, 1.3978e+00, -5.7526e+00, 1.7781e+01, -2.8142e+01, 2.0967e+01, -7.0341e+00, 8.437e-01, 0.0, 0.0),
    7: (-4.4107, -1.0957e+00, 7.573e+00, -1.5103e+01, 1.1592e+01, -3.0304e+00, 0.0, 0.0, 0.0, 0.0),
    8: (-11.618, -2.0417e+00, 2.1846e+00, 1.9978e+01, -6.7018e+01, 8.4291e+01, -4.678e+01, 9.2267e+00, 0.0, 0.0),
    9: (-4.2348, -1.6276e+00, 4.0717e+00, -8.7697e+00, 1.2395e+01, -9.1051e+00, 3.1802e+00, -4.2001e-01, 0.0, 0.0),
    10: (9.916, 3.7306e-01, -5.4487e-01, 4.8146e-01, -2.5336e-01, 7.5232e-02, -1.1673e-02, 7.0586e-04, 0.0, 0.0),
    11: (4.3008, -7.1179e-02, -3.9304e-01, 1.1478e+00, -1.7498e+00, 1.7238e+00, -1.0877e+00, 4.1481e-01, -8.6158e-02, 7.4326e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11194126B2/embodiment-6")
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
