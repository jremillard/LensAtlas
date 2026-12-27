"""US11391919B2/embodiment-9: telephoto lens, 6 elements, 13.68 mm, f/3.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 13.68 / 3.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.063, 1.541, (1.534, 55.9)),  # 1
    (34.238, 0.08, None),
    (INF, 0.092, None),  # 3: stop
    (28.371, 0.28, (1.614, 26)),
    (4.435, 0.519, None),  # 5
    (16.401, 0.266, (1.566, 37.4)),
    (4.518, 0.116, None),
    (3.911, 1.742, (1.583, 59.5)),
    (-38.773, 0.786, None),
    (-2.608, 0.399, (1.566, 37.4)),  # 10
    (-77.6, 0.122, None),
    (INF, -0.072, None),
    (4.066, 0.539, (1.669, 19.5)),
    (11.03, 3.0, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 3.021, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.32896, 1.2176e-03, 4.1244e-04, 9.6363e-05, -9.5154e-05, 4.0271e-05, -7.9417e-06, 6.7718e-07),
    2: (90.0, 9.949e-03, -1.409e-02, 1.1137e-02, -4.687e-03, 1.068e-03, -1.2e-04, 5.2162e-06),
    4: (-39.05, 4.066e-02, -6.4514e-02, 5.4239e-02, -2.5655e-02, 6.9496e-03, -1.0048e-03, 5.9788e-05),
    5: (5.0931, 3.1533e-02, -6.4673e-02, 5.4491e-02, -2.3974e-02, 5.0345e-03, -2.7629e-04, -4.0207e-05),
    6: (87.329, -7.4755e-02, 3.5113e-02, -9.8477e-03, -5.9833e-04, 9.6635e-04, -1.5327e-04, 0.0),
    7: (-11.585, -7.4647e-02, 5.7922e-02, -3.4886e-02, 1.2719e-02, -2.7238e-03, 3.2187e-04, -1.7434e-05),
    8: (-21.297, 3.9115e-02, -1.5671e-02, 4.8172e-03, -7.8973e-04, 4.3273e-05, 0.0, 0.0),
    9: (90.0, 9.2935e-03, -8.8059e-03, 4.8545e-03, -1.4762e-03, 1.1261e-04, 0.0, 0.0),
    10: (-14.612, -5.5281e-03, -2.0778e-02, -2.7862e-04, 7.8794e-03, -4.1821e-03, 6.6887e-04, 0.0),
    11: (-99.0, 6.2162e-02, -2.2506e-03, -6.6645e-02, 7.3851e-02, -3.8595e-02, 1.0723e-02, -1.3421e-03),
    13: (-31.369, -3.0851e-03, 2.9654e-02, -6.2323e-02, 5.4894e-02, -2.7391e-02, 7.8409e-03, -1.0568e-03),
    14: (-99.0, -3.0229e-02, 1.5315e-02, -1.1347e-02, 4.3781e-03, -7.474e-04, -2.7886e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11391919B2/embodiment-9")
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
