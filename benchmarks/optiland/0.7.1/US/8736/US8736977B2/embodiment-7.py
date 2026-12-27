"""US8736977B2/embodiment-7: miniature camera lens, 5 elements, 4.19 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.19 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.78063, 0.565, (1.544, 55.9)),  # 1
    (-10.9814, -0.02, None),
    (INF, 0.16, None),  # 3: stop
    (-5.045, 0.24, (1.633, 23.4)),
    (-27.4725, 0.521, None),  # 5
    (-1.52957, 0.262, (1.633, 23.4)),
    (-2.03364, 0.473, None),
    (-1.90738, 0.537, (1.544, 55.9)),
    (-1.67583, 0.05, None),
    (2.42618, 1.181, (1.535, 56.3)),  # 10
    (1.61651, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.333, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.39107, 2.53158e-02, -2.9675e-02, 3.50828e-02, -5.0363e-02, 0.0, 0.0, 0.0),
    2: (-90.0, -2.67951e-02, 2.31688e-03, -3.42562e-02, 4.13207e-03, 0.0, 0.0, 0.0),
    4: (-13.7733, 2.35738e-03, 1.61351e-02, -1.86944e-02, 0.0, 0.0, 0.0, 0.0),
    5: (-40.1992, -2.79672e-02, -3.27351e-03, -4.91522e-02, 0.0, 0.0, 0.0, 0.0),
    6: (0.496258, -1.21043e-01, 6.43241e-02, -2.22594e-02, 6.3619e-02, 0.0, 0.0, 0.0),
    7: (-0.222542, -2.13186e-02, 3.06813e-02, 1.23991e-02, 2.43583e-02, 0.0, 0.0, 0.0),
    8: (0.693234, 2.63236e-01, -2.46402e-01, 1.49732e-01, -5.23644e-02, 7.82251e-03, 0.0, 0.0),
    9: (-0.798498, 4.39954e-02, -1.38651e-02, 5.04755e-03, -7.98703e-03, 8.31541e-03, -3.16451e-03, 3.88477e-04),
    10: (-5.11259, -1.31948e-01, 6.2504e-02, -1.40443e-02, 1.72218e-03, -1.0744e-04, 2.46708e-06, 0.0),
    11: (-4.30749, -6.076e-02, 2.02565e-02, -4.6029e-03, 6.23448e-04, -4.24228e-05, 1.0213e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8736977B2/embodiment-7")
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
