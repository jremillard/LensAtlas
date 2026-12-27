"""US10379322B2/embodiment-11: miniature camera lens, 5 elements, 9.46 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 9.46 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 5.2, (1.517, 64.2)),  # 1
    (INF, 0.8, None),
    (2.716, 1.108, (1.545, 56.1)),
    (-142.857, 0.016, None),
    (INF, 0.168, None),  # 5: stop
    (-6.267, 0.25, (1.614, 26)),
    (2.767, 0.319, None),
    (4.273, 0.461, (1.66, 20.4)),
    (-6.611, 0.04, None),
    (-12.087, 0.345, (1.544, 56)),  # 10
    (-2.406, 0.04, None),
    (3.792, 0.3, (1.614, 26)),
    (1.359, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.2, None),  # 15
    (INF, 5.2, (1.517, 64.2)),
    (INF, 2.047, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-0.72181, 5.8743e-04, 4.7542e-03, -3.7242e-03, 1.1532e-03, -1.9132e-04, 0.0, 0.0),
    4: (90.0, 5.8949e-03, -9.4563e-04, 2.2802e-03, -1.5633e-03, 1.9668e-04, 0.0, 0.0),
    6: (-99.0, -1.1276e-01, 1.3995e-01, -8.1439e-02, 2.6807e-02, -4.7326e-03, 3.4313e-04, 0.0),
    7: (-9.5088, -1.2682e-01, 1.2675e-01, -5.4422e-02, 6.0501e-03, 3.0098e-03, -1.0884e-03, 1.0186e-04),
    8: (-14.956, -5.2127e-02, 1.2139e-03, 2.5899e-02, -1.5984e-02, 4.2871e-03, -5.5731e-04, 2.7584e-05),
    9: (-79.317, 4.592e-02, -1.2128e-01, 1.2637e-01, -6.7176e-02, 2.0559e-02, -3.4189e-03, 2.4041e-04),
    10: (53.912, 6.8706e-02, -1.4343e-01, 1.4274e-01, -6.7559e-02, 1.715e-02, -2.2941e-03, 1.4563e-04),
    11: (-26.686, 2.4998e-02, -7.9188e-02, 1.0654e-01, -6.1405e-02, 1.92e-02, -3.2068e-03, 2.3366e-04),
    12: (-2.7415, 4.5745e-02, -1.7727e-01, 2.2409e-01, -1.5446e-01, 5.9089e-02, -1.1684e-02, 9.2082e-04),
    13: (-7.2067, 6.2182e-02, -1.3592e-01, 1.4997e-01, -1.0348e-01, 4.2215e-02, -9.2182e-03, 8.2352e-04),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 6, 3: 8, 4: 10, 5: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10379322B2/embodiment-11")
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
