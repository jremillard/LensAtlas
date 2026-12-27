"""US9405100B2/embodiment-5: miniature camera lens, 6 elements, 3.53 mm, f/2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.53 / 2.28

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.125, None),  # 1: stop
    (2.098, 0.412, (1.57, 57.5)),
    (-9.769, 0.04, None),
    (3.157, 0.23, (1.64, 23.3)),
    (1.611, 0.236, None),  # 5
    (7.409, 0.439, (1.544, 55.9)),
    (6.642, 0.167, None),
    (72.487, 0.354, (1.544, 55.9)),
    (-2.019, 0.292, None),
    (-0.951, 0.28, (1.633, 23.4)),  # 10
    (-1.369, 0.199, None),
    (1.577, 0.803, (1.544, 55.9)),
    (1.134, 0.6, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.3, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.029182, -6.1716e-03, -1.9011e-02, 2.5131e-02, -1.0473e-01, 1.711e-01, -1.4692e-01, 0.0),
    3: (-40.0, 3.7462e-03, 9.0896e-02, -2.106e-01, 2.9488e-02, 7.3654e-02, -6.9236e-02, 0.0),
    4: (-39.74, -3.0152e-02, 1.3569e-01, -1.8667e-01, -1.0551e-01, 7.7073e-02, 2.8732e-02, 0.0),
    5: (-8.7375, -2.1965e-02, 2.8108e-02, 7.4668e-02, -3.2137e-01, 2.6333e-01, -4.5979e-02, 0.0),
    6: (-0.24782, -1.0134e-01, -3.5725e-02, 1.142e-01, 1.2721e-02, -1.9191e-02, 0.0, 0.0),
    7: (-10.194, -1.0225e-01, -7.1141e-03, -7.4579e-02, 2.1331e-02, 1.2521e-02, 0.0, 0.0),
    8: (0.0, -1.1202e-01, -1.0862e-02, -2.6754e-03, -8.2421e-02, -1.8457e-02, 1.839e-01, -1.0137e-01),
    9: (0.90561, -3.1565e-02, -2.2451e-02, 3.7699e-02, 5.9365e-02, -4.3189e-03, -7.3347e-03, 0.0),
    10: (-5.5036, -6.6246e-02, -3.0597e-02, 1.5841e-01, -8.0997e-02, -1.0397e-02, 1.264e-02, -2.8705e-03),
    11: (-0.71634, 1.4768e-01, -5.5223e-02, 2.0759e-02, 1.3723e-02, -4.6091e-03, -4.5883e-03, 1.5255e-03),
    12: (-15.362, -1.7629e-01, 9.2042e-02, -5.7974e-02, 3.2714e-02, -1.0165e-02, 1.5483e-03, -9.1738e-05),
    13: (-6.1704, -7.4355e-02, 3.0461e-02, -1.2184e-02, 3.5168e-03, -6.6148e-04, 6.9342e-05, -2.9676e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9405100B2/embodiment-5")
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
