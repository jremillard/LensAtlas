"""US9201215B2/embodiment-3: miniature camera lens, 5 elements, 2.92 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.92 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.207, None),  # 1: stop
    (1.073, 0.524, (1.544, 55.9)),
    (12.105, 0.05, None),
    (-3.532, 0.22, (1.639, 23.5)),
    (-9.947, 0.311, None),  # 5
    (-27.23, 0.234, (1.639, 23.5)),
    (-41.205, 0.206, None),
    (-1.752, 0.292, (1.639, 23.5)),
    (-2.656, 0.048, None),
    (1.652, 0.752, (1.535, 55.7)),  # 10
    (1.269, 0.4, None),
    (INF, 0.175, (1.517, 64.2)),
    (INF, 0.238, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.088272, -8.1711e-02, 5.9135e-01, -4.0572e+00, 1.2085e+01, -1.8549e+01, 9.5583e+00, 0.0),
    3: (7.8704, -1.2896e-01, -2.1986e+00, 1.2989e+01, -3.7566e+01, 5.3869e+01, -3.0556e+01, 0.0),
    4: (3.9137, -2.1753e-02, -5.1918e-01, 7.8898e+00, -2.8153e+01, 4.6997e+01, -2.8505e+01, 0.0),
    5: (8.2538, 9.8605e-02, 7.514e-01, -3.4001e-01, 9.3291e-01, -7.3588e+00, 1.3144e+01, 0.0),
    6: (10.0, -2.9205e-01, -6.8458e-01, -8.0504e+00, 7.5892e+01, -2.714e+02, 4.5361e+02, -2.9424e+02),
    7: (10.0, 3.0676e-01, -3.0025e+00, 3.5689e+00, 7.7655e+00, -3.2378e+01, 4.3118e+01, -1.9896e+01),
    8: (-10.0, 1.5765e+00, -4.9597e+00, 7.3322e+00, -7.4256e+00, 4.7779e+00, -1.5686e+00, 1.8976e-01),
    9: (1.8259, 9.0316e-01, -1.7497e+00, 1.3975e+00, -2.4313e-01, -3.6326e-01, 2.4485e-01, -4.8115e-02),
    10: (-2.2506, -6.1169e-01, 3.0758e-01, 3.8038e-02, -7.6126e-02, 1.9385e-02, 3.98e-04, -5.2021e-04),
    11: (-4.8588, -2.915e-01, 2.7772e-01, -2.4535e-01, 1.4744e-01, -5.4536e-02, 1.0885e-02, -8.797e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9201215B2/embodiment-3")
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
