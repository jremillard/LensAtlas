"""US10386605B2/embodiment-7: zoom lens, 5 elements, 9.99 to 9.79 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3

POSITIONS = {  # focal length, F-number, object distance, d5, d17
    1: (9.99, 2.8, INF, 0.367, 0.682),
    2: (9.79, 2.8, 400.0, 0.42, 0.685),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (0.3217, -2.2026e-03, 5.9217e-05, -1.7406e-04, 4.4954e-05, -5.9234e-06, 0.0),
    5: (46.331, 1.9264e-02, -2.0933e-03, 1.1625e-03, -3.8814e-04, 3.2638e-04, 0.0),
    6: (-13.677, 7.6874e-02, -6.6196e-02, 3.2657e-02, -7.6745e-03, 6.9543e-04, 0.0),
    7: (-47.935, 2.8271e-01, -3.6008e-01, 2.9193e-01, -1.6195e-01, 5.5728e-02, -8.2978e-03),
    8: (27.944, 7.5942e-02, -2.2878e-01, 2.0959e-01, -1.1951e-01, 4.3388e-02, -6.7369e-03),
    9: (30.324, -5.253e-02, -1.062e-03, 3.428e-02, -5.055e-03, -7.0112e-03, 2.4665e-03),
    10: (-4.0348, 2.1838e-02, 4.2724e-03, 4.0614e-02, -4.4695e-02, 1.6927e-02, -2.694e-03),
    11: (-16.12, 3.078e-02, 4.6343e-02, -7.2748e-02, 4.0027e-02, -1.0491e-02, 1.0746e-03),
    12: (-6.8825, -1.0981e-01, 7.4213e-02, -8.9219e-02, 5.2804e-02, -1.3026e-02, 1.1762e-03),
    13: (72.913, -8.4919e-02, 3.4875e-02, -2.9555e-02, 1.6995e-02, -4.7038e-03, 5.2824e-04),
}  # fmt: skip


def rows(d5, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 5.0, (1.66, 20.4)),  # 1
        (INF, 1.024, None),
        (INF, -0.724, None),  # 3: stop
        (2.608, 2.106, (1.544, 55.9)),
        (-49.903, d5, None),  # 5
        (-2.193, 0.461, (1.66, 20.4)),
        (-6.505, 0.144, None),
        (8.55, 0.626, (1.66, 20.4)),
        (-8.918, 0.348, None),
        (-1.946, 0.514, (1.615, 26)),  # 10
        (-4.198, 0.126, None),
        (11.083, 0.441, (1.544, 55.9)),
        (15.791, 0.2, None),
        (INF, 0.21, (1.517, 64.2)),
        (INF, 0.2, None),  # 15
        (INF, 5.1, (1.544, 55.9)),
        (INF, d17, None),
    ]


ELEMENTS = {1: 4, 2: 6, 3: 8, 4: 10, 5: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10386605B2/embodiment-7")
    lens.surfaces.add(index=0, thickness=distance)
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


out = {}
for position, (focal, f_number, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, distance=distance)
    out[f"f_{position}"] = value(lens.paraxial.f2())
for number, front in ELEMENTS.items():
    radius, thickness, _ = table[front]  # the rear surface, with air behind it
    pair = [table[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
