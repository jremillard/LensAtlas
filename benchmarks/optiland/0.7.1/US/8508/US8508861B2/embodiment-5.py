"""US8508861B2/embodiment-5: wide-angle lens, 5 elements, 2.27 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.27 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.1238, 1.3, (1.535, 56.3)),  # 1
    (1.6, 3.382, None),
    (-41.7548, 1.8, (1.633, 23.4)),
    (-4.1154, 0.379, None),
    (INF, 0.173, None),  # 5: stop
    (-13.587, 1.244, (1.535, 56.3)),
    (-1.78113, 0.08, None),
    (17.7305, 0.4, (1.65, 21.4)),
    (2.04781, 0.2, None),
    (5.2426, 1.096, (1.535, 56.3)),  # 10
    (-5.2619, 1.5, None),
    (INF, 0.3, (1.516, 64.1)),
    (INF, 0.7, None),
    (INF, 0.4, (1.516, 64.1)),
    (INF, 1.286, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.541742, 5.36621e-04, -6.95998e-05, 1.88527e-06, -1.47662e-08, 0.0, 0.0),
    2: (-0.763361, 1.10464e-02, 1.17812e-03, 3.04088e-04, -2.42901e-07, 0.0, 0.0),
    3: (101.413, -1.33802e-02, -2.51058e-04, -4.45323e-04, 9.34199e-05, 0.0, 0.0),
    4: (-25.4194, -4.33064e-02, 1.85721e-02, -5.78485e-03, 8.00866e-04, 0.0, 0.0),
    6: (0.0, -9.03057e-03, -3.37789e-02, 3.1321e-02, -2.24938e-02, 0.0, 0.0),
    7: (0.337664, 3.96691e-02, -3.78724e-02, 2.06769e-02, -4.19004e-03, 0.0, 0.0),
    8: (-50.0, -6.2613e-02, -1.76049e-02, 1.48399e-02, -3.40618e-03, 0.0, 0.0),
    9: (-3.25544, -3.87142e-02, 8.447e-03, -6.21278e-04, -1.77892e-04, 0.0, 0.0),
    10: (1.34016, 1.45063e-02, -9.82087e-03, 2.57506e-03, -2.5226e-04, -1.48324e-05, 3.6107e-06),
    11: (-2.12649, -3.76575e-03, -1.21103e-03, 8.83866e-04, -4.51049e-05, 3.59946e-06, 3.69559e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8508861B2/embodiment-5")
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
