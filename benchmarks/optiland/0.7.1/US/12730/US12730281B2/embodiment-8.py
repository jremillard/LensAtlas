"""US12730281B2/embodiment-8: camera lens, 4 elements, 13.49 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 13.49 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.4, None),  # 1
    (5.9833, 1.187, (1.806, 40.7)),
    (-8.0264, 0.396, None),
    (-5.6013, 0.34, (1.544, 56)),
    (29.916, 0.071, None),  # 5
    (12.4927, 0.29, (1.669, 19.5)),
    (3.32, 0.518, None),
    (-112.6412, 0.475, (1.534, 56)),
    (-7.1246, -0.128, None),
    (INF, 0.582, None),  # 10: stop
    (INF, 14.42, (1.697, 55.5)),
    (INF, 0.1, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.706, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    2: (-1.34761, 3.2966278e-04, 6.4353907e-04, -4.2702657e-04, 8.0195051e-05, 2.1266018e-05, -1.3667041e-05, 2.7674286e-06, -2.5719487e-07, 9.2741741e-09, 0.0, 0.0),
    3: (0.925294, 1.4167576e-02, -5.2965335e-03, 7.0570671e-04, 5.2995988e-04, -3.1406987e-04, 7.6305048e-05, -9.6530403e-06, 6.0855673e-07, -1.4370101e-08, 0.0, 0.0),
    4: (-25.5612, 6.6160055e-02, -9.5631186e-02, 6.8008694e-02, -2.7122954e-02, 5.2362405e-03, 2.5715343e-04, -4.1887044e-04, 1.1038187e-04, -1.4871845e-05, 1.0560425e-06, -3.1198167e-08),
    5: (0.0, 7.3581705e-02, -7.079075e-02, -3.9790576e-02, 1.172631e-01, -9.2738847e-02, 3.7275344e-02, -7.8346845e-03, 5.8743804e-04, 7.9644765e-05, -1.8989847e-05, 1.084477e-06),
    6: (0.0, -5.183604e-02, 1.3201692e-01, -2.3512998e-01, 2.4962113e-01, -1.6148345e-01, 6.5428705e-02, -1.6711258e-02, 2.6284305e-03, -2.3769167e-04, 1.055578e-05, -1.5251409e-07),
    7: (-4.03128, -6.5189817e-02, 1.3514419e-01, -1.8863539e-01, 1.7881526e-01, -1.1777215e-01, 5.4794074e-02, -1.814867e-02, 4.2124542e-03, -6.4715303e-04, 5.7994892e-05, -2.2258797e-06),
    8: (0.0, -8.4197537e-03, 1.2728407e-02, -1.9905595e-02, 8.3430814e-03, 4.1743373e-03, -5.6732141e-03, 2.3646449e-03, -4.4937421e-04, 3.294301e-05, 0.0, 0.0),
    9: (-3.66778, 3.0616495e-05, 7.2411889e-03, -1.5377053e-02, 1.2959763e-02, -5.2903075e-03, 8.2287501e-04, 1.1859335e-04, -5.7680311e-05, 5.5384412e-06, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12730281B2/embodiment-8")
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
