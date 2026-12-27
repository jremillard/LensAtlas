"""US10698178B2/embodiment-5: camera lens, 7 elements, 12 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 12 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (24.578, 0.5, (1.518, 63.5)),  # 1
    (42.628, 0.049, None),
    (2.951, 2.407, (1.507, 70.5)),
    (-56.995, -0.039, None),
    (INF, 0.317, None),  # 5: stop
    (-5.286, 0.426, (1.582, 30.2)),
    (2.791, 0.055, None),
    (2.002, 0.467, (1.53, 58)),
    (3.234, 0.5, None),
    (5.239, 0.35, (1.614, 26)),  # 10
    (2.347, 0.05, (1.485, 53.2)),
    (2.525, 0.495, (1.669, 19.4)),
    (7.29, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 5.126, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-89.008, -8.1368e-04, 3.9752e-03, -3.685e-03, 1.3694e-03, -2.5973e-04, 2.4587e-05, -9.2155e-07),
    2: (-99.0, 8.7446e-03, -3.1557e-03, -1.4207e-03, 1.127e-03, -2.8061e-04, 3.0943e-05, -1.2885e-06),
    3: (0.053136, 7.0194e-03, -6.2136e-03, 1.492e-03, 3.6991e-05, -7.8798e-05, 1.3151e-05, -8.0988e-07),
    4: (97.165, 2.8192e-02, -6.1882e-02, 5.6118e-02, -2.8462e-02, 8.1852e-03, -1.2632e-03, 8.1749e-05),
    6: (-34.274, 1.7248e-01, -3.2534e-01, 3.4635e-01, -2.1576e-01, 7.8069e-02, -1.5265e-02, 1.2517e-03),
    7: (2.9279, 1.8541e-01, -8.5633e-02, -6.8147e-01, 1.3678e+00, -1.1097e+00, 4.2349e-01, -6.314e-02),
    8: (0.82739, -8.6469e-02, 4.3286e-01, -1.3106e+00, 1.8117e+00, -1.2711e+00, 4.4711e-01, -6.3384e-02),
    9: (4.3597, -1.4792e-01, 3.3475e-01, -4.9193e-01, 4.7991e-01, -2.8047e-01, 9.5655e-02, -1.5705e-02),
    10: (1.8126, -7.9172e-02, 1.2425e-01, -1.5119e-01, 1.0723e-01, -4.0762e-02, 8.3805e-03, -7.7674e-04),
    11: (-51.819, 1.9249e-01, 4.4755e-01, -1.2099e+00, 1.2081e+00, -6.6123e-01, 1.9163e-01, -2.2624e-02),
    12: (-6.031, -2.401e-02, 5.5226e-01, -1.1885e+00, 1.2049e+00, -6.8389e-01, 2.0458e-01, -2.4917e-02),
    13: (4.1007, -3.9273e-02, 3.6174e-02, -7.4491e-02, 8.2845e-02, -4.8117e-02, 1.4089e-02, -1.6369e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 7: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10698178B2/embodiment-5")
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
