"""US9625680B2/embodiment-5: wide-angle lens, 5 elements, 2.81 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.81 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.117, 0.343, (1.542, 62.9)),  # 1
    (4.84, 0.03, None),
    (INF, 0.278, None),  # 3: stop
    (4.523, 0.431, (1.544, 55.9)),
    (-4.533, 0.274, None),  # 5
    (-0.844, 0.495, (1.544, 55.9)),
    (-1.11, 0.04, None),
    (16.603, 0.35, (1.65, 21.4)),
    (5.754, 0.05, None),
    (1.127, 0.594, (1.544, 55.9)),  # 10
    (1.374, 0.8, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.331, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.79025, -3.1713e-02, -4.1228e-01, 8.5935e-01, -6.3456e-01, -3.2492e+00, 7.1155e+00, -4.416e+00),
    2: (10.835, -1.943e-01, 1.728e-02, -2.7308e-01, -4.3511e+00, 1.8437e+01, -2.6357e+01, 1.2216e+01),
    4: (5.0, -1.8965e-01, 2.3297e-01, -4.7428e+00, 2.34e+01, -6.6749e+01, 8.8459e+01, -4.094e+01),
    5: (-11.413, -2.1081e-01, 3.3912e-01, -1.5459e+00, 1.848e+00, 1.3532e+00, -5.92e+00, 4.2328e+00),
    6: (-5.2817, -5.5314e-01, -3.6776e-02, 1.8917e+00, 1.1129e+00, -7.6606e+00, 7.684e+00, -2.5026e+00),
    7: (-0.53978, -2.9491e+00, 1.3877e+01, -3.6761e+01, 5.8171e+01, -5.2208e+01, 2.4552e+01, -4.7277e+00),
    8: (-1.0, -3.4759e+00, 1.1887e+01, -2.4215e+01, 2.8731e+01, -1.9415e+01, 7.0065e+00, -1.0658e+00),
    9: (-10.0, -1.2743e+00, 2.7904e+00, -3.8252e+00, 3.0804e+00, -1.4111e+00, 3.4415e-01, -3.4988e-02),
    10: (-17.094, 2.097e-01, -2.1275e-01, 1.0002e-01, -2.5749e-02, 3.4731e-03, -1.9281e-04, 0.0),
    11: (-7.5372, 9.8525e-02, -8.5732e-02, 3.2328e-02, -6.5673e-03, 6.8757e-04, -2.9349e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9625680B2/embodiment-5")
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
