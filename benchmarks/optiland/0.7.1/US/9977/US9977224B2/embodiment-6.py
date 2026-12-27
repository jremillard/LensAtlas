"""US9977224B2/embodiment-6: miniature camera lens, 6 elements, 6.23 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.23 / 1.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.224, None),  # 1: stop
    (2.229, 1.793, (1.535, 55.8)),
    (-6.4, 0.147, None),
    (-6.988, 0.207, (1.671, 19.5)),
    (19.518, 0.069, None),  # 5
    (4.04, 0.367, (1.535, 55.8)),
    (2.617, 1.114, None),
    (69.131, 0.342, (1.639, 23.3)),
    (-7.579, 0.054, None),
    (-3.227, 0.39, (1.583, 30.2)),  # 10
    (11.687, 0.118, None),
    (5.446, 1.2, (1.671, 19.5)),
    (6.097, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.377, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.3053, 1.277e-02, -5.7648e-04, 9.446e-04, -2.2821e-04, 2.2541e-05, 0.0, 0.0),
    3: (7.9134, 9.105e-02, -5.388e-02, 1.9526e-02, -3.6552e-03, 2.8968e-04, 0.0, 0.0),
    4: (-14.106, 2.4043e-01, -2.1405e-01, 9.4325e-02, -1.9901e-02, 1.6205e-03, 0.0, 0.0),
    5: (-89.083, 3.292e-01, -2.3717e-01, 2.3963e-02, 3.9284e-02, -1.0735e-02, 0.0, 0.0),
    6: (-10.436, 1.8516e-01, -6.2838e-02, -8.4047e-02, 7.4392e-02, -1.5875e-02, 0.0, 0.0),
    7: (-5.5542, 3.1173e-02, 1.9963e-02, -4.4309e-02, 2.821e-02, -6.371e-03, 0.0, 0.0),
    8: (-65.419, -1.124e-01, 9.556e-02, -1.8283e-01, 1.497e-01, -8.102e-02, 1.8809e-02, 0.0),
    9: (-49.065, -2.7593e-01, 3.0789e-01, -3.3762e-01, 2.5483e-01, -1.1347e-01, 2.1091e-02, 0.0),
    10: (-10.831, -1.9605e-01, 2.287e-01, -2.2427e-01, 1.7435e-01, -7.7658e-02, 1.3268e-02, 0.0),
    11: (-21.517, -4.7704e-02, 1.0398e-02, 3.4695e-03, -6.499e-03, 2.2119e-03, -2.4512e-04, 0.0),
    12: (-82.72, -4.2763e-02, -3.8864e-02, 6.5118e-02, -4.0835e-02, 1.3226e-02, -2.1648e-03, 1.4088e-04),
    13: (4.9021, -6.5073e-02, 1.5401e-02, -4.5988e-03, 1.2162e-03, -2.3055e-04, 2.6594e-05, -1.4608e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9977224B2/embodiment-6")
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
