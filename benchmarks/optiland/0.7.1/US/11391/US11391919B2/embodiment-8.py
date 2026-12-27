"""US11391919B2/embodiment-8: telephoto lens, 6 elements, 17.53 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 17.53 / 3.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.129, None),  # 1
    (4.045, 2.316, (1.534, 55.9)),
    (-14.096, 0.035, None),
    (-19.024, 0.45, (1.679, 18.4)),
    (-96.624, 0.125, None),  # 5
    (26.185, 0.5, (1.622, 24.7)),
    (6.107, 0.351, None),
    (INF, 0.081, None),  # 8: stop
    (14.936, 0.745, (1.515, 56.6)),
    (13.989, 1.31, None),  # 10
    (-9.843, 0.503, (1.583, 30.2)),
    (4.768, 0.05, None),
    (4.822, 0.661, (1.679, 18.4)),
    (31.681, 3.0, None),
    (INF, 0.145, (1.517, 64.2)),  # 15
    (INF, 4.704, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.99824, 1.1747e-03, 7.7908e-05, -1.0764e-05, -4.1373e-06, 1.0903e-06, -1.3586e-07, 6.8662e-09),
    3: (19.036, 1.3007e-02, -8.7458e-03, 3.1485e-03, -6.769e-04, 8.973e-05, -6.7128e-06, 2.208e-07),
    4: (48.554, 3.7822e-02, -2.3962e-02, 8.8688e-03, -2.0516e-03, 2.9399e-04, -2.3772e-05, 8.4028e-07),
    5: (-30.035, 5.6001e-02, -4.9564e-02, 2.0536e-02, -5.2265e-03, 8.4016e-04, -7.7626e-05, 3.1456e-06),
    6: (90.0, -1.0878e-03, -2.6193e-02, 1.6289e-02, -4.9899e-03, 8.865e-04, -8.6609e-05, 3.627e-06),
    7: (-1.2951, -3.2625e-02, 1.8018e-02, -3.7263e-03, 4.2216e-04, -3.3561e-05, 1.6533e-06, 0.0),
    9: (15.033, 2.8522e-02, -1.2316e-03, -1.7148e-03, 4.363e-04, -4.568e-05, 0.0, 0.0),
    10: (0.0, 3.3926e-02, -1.1508e-02, 5.2013e-04, 5.0376e-05, -6.3981e-06, 0.0, 0.0),
    11: (-79.589, -3.8436e-03, -2.5464e-02, 9.012e-03, -2.6294e-03, 6.1402e-04, -5.9927e-05, 0.0),
    12: (4.2726, 3.0502e-04, -2.0967e-02, 7.313e-03, -1.573e-03, 3.1315e-04, -3.8271e-05, 0.0),
    13: (-8.7052, -3.0572e-03, 6.4633e-03, -2.2169e-03, 4.4896e-04, -1.0559e-05, -5.878e-06, 0.0),
    14: (52.758, -1.1114e-02, 5.4418e-03, -7.6473e-04, 6.3035e-04, -3.8247e-04, 9.693e-05, -8.965e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11391919B2/embodiment-8")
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
