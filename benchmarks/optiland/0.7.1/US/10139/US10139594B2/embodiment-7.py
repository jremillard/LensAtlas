"""US10139594B2/embodiment-7: camera lens, 4 elements, 10.09 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 10.09 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.695, None),  # 1: stop
    (2.594, 1.531, (1.544, 56)),
    (-70.682, 0.229, None),
    (-5.73, 1.728, (1.607, 26.6)),
    (16.486, 0.542, None),  # 5
    (-12.97, 1.204, (1.66, 20.4)),
    (-5.628, 0.433, None),
    (-3.055, 0.43, (1.634, 23.8)),
    (-6.13, 0.595, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 3.163, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.16798, -3.4096e-03, 1.1663e-03, -2.0145e-03, 1.1707e-03, -4.4302e-04, 1.0777e-04, -1.1676e-05),
    3: (-89.745, -5.6502e-03, -7.6076e-04, -4.6823e-04, 1.6065e-03, 5.7443e-04, -1.907e-04, 0.0),
    4: (8.9938, 1.238e-02, -1.3443e-03, 3.1465e-03, 1.8021e-03, -4.2952e-04, 1.9949e-05, 0.0),
    5: (87.695, -5.0516e-03, 2.9221e-03, 9.5752e-04, -2.4377e-04, 3.5021e-04, 0.0, 0.0),
    6: (-90.005, -6.501e-02, 5.2741e-04, -1.6566e-02, 1.5517e-02, -7.108e-03, 1.3753e-03, 0.0),
    7: (-5.6432, -3.3529e-02, 7.7618e-03, -6.328e-04, 2.4406e-04, -1.5516e-04, 2.4113e-05, 0.0),
    8: (-0.46108, 3.5288e-02, 1.9292e-02, -9.1022e-03, 1.9283e-03, -2.3994e-04, 1.7487e-05, -5.7635e-07),
    9: (-2.7457, 2.8294e-02, 7.9456e-03, -5.3639e-03, 1.5306e-03, -2.5427e-04, 2.3228e-05, -8.8194e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10139594B2/embodiment-7")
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
