"""US9864165B2/embodiment-9: miniature camera lens, 5 elements, 6.33 mm, f/2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.33 / 2.82

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.687, 0.93, (1.544, 55.9)),  # 1
    (-15.93, 0.046, None),
    (INF, 0.046, None),  # 3: stop
    (-19.768, 0.399, (1.639, 23.5)),
    (2.832, 0.643, None),  # 5
    (9.339, 0.419, (1.639, 23.5)),
    (-21.534, 0.506, None),
    (-5.085, 0.35, (1.544, 55.9)),
    (-22.826, 0.936, None),
    (-3.09, 0.558, (1.535, 55.7)),  # 10
    (-17.1, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.495, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.9381, 1.2306e-01, -7.4165e-02, 7.5628e-02, -7.2173e-02, 4.0535e-02, -9.8933e-03),
    2: (10.013, -1.1949e-01, 2.9374e-01, -4.2786e-01, 4.1393e-01, -2.2864e-01, 5.0837e-02),
    4: (69.603, -1.6738e-01, 5.223e-01, -8.4113e-01, 9.4486e-01, -6.1393e-01, 1.6499e-01),
    5: (6.1302, -9.6001e-02, 2.5759e-01, -3.1805e-01, 2.9326e-01, -1.407e-01, -3.4515e-03),
    6: (-24.36, -7.8012e-02, 1.2954e-03, 1.7101e-01, -1.0782e-01, 1.8708e-02, 0.0),
    7: (90.0, -1.0881e-01, 1.8493e-02, 8.0405e-02, 1.255e-02, -2.0874e-02, 0.0),
    8: (14.838, -1.154e-01, -1.5883e-01, 2.5651e-01, -4.1586e-02, -6.7489e-02, 2.5246e-02),
    9: (-8.3513, -3.7376e-02, -1.237e-01, 2.0542e-01, -1.219e-01, 3.2119e-02, -3.2178e-03),
    10: (1.4122, -5.497e-02, 2.1087e-02, -1.2114e-02, 1.069e-02, -3.5243e-03, 3.9213e-04),
    11: (29.186, -9.8164e-02, 3.3451e-02, -1.1191e-02, 3.0596e-03, -4.9514e-04, 3.1761e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9864165B2/embodiment-9")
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
