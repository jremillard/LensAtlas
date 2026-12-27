"""US10545315B2/embodiment-10: miniature camera lens, 5 elements, 8.78 mm, f/2.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 8.78 / 2.63

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.21, 1.29, (1.545, 56)),  # 1
    (-13.835, 0.05, None),
    (INF, 0.116, None),  # 3: stop
    (-4.937, 0.552, (1.614, 26)),
    (10.036, 0.354, None),  # 5
    (-60.972, 1.147, (1.66, 20.4)),
    (-3.943, 0.273, None),
    (-2.475, 0.35, (1.65, 21.5)),
    (-4.587, 0.581, None),
    (-2.325, 0.821, (1.614, 26)),  # 10
    (-4.563, 1.41, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 1.325, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.13278, -1.4579e-03, -1.3302e-04, 1.6058e-05, -1.1063e-04, 7.994e-05, -2.4617e-05, 0.0),
    2: (-19.251, 1.8162e-02, -1.0955e-02, 5.5663e-03, -1.4406e-03, -1.207e-04, 1.066e-04, 0.0),
    4: (7.4853, 5.8158e-02, -2.8813e-02, 1.6246e-02, -4.0417e-03, 2.9266e-05, 2.2912e-04, 0.0),
    5: (-29.864, 4.1913e-02, -2.527e-02, 7.9759e-03, 2.3843e-03, -2.3645e-03, 5.6435e-04, 0.0),
    6: (99.0, -2.89e-02, -1.4928e-02, -5.8608e-03, 6.2617e-03, -3.0531e-03, 3.0917e-04, 0.0),
    7: (-12.068, -4.2942e-02, -1.4294e-02, 1.8803e-02, -1.1041e-02, 3.3258e-03, -3.3392e-04, 0.0),
    8: (-13.017, 3.6606e-02, 5.555e-03, -5.3289e-02, 6.2893e-02, -3.6845e-02, 1.0934e-02, -1.2101e-03),
    9: (-30.454, 1.1098e-01, -5.3459e-03, -7.0668e-02, 9.2955e-02, -5.8182e-02, 1.8869e-02, -2.4622e-03),
    10: (0.65875, 2.0625e-02, 4.4711e-02, -1.5333e-01, 2.1453e-01, -1.6024e-01, 6.2521e-02, -9.9427e-03),
    11: (4.3954, 1.9551e-03, 7.3256e-03, -1.1096e-02, 5.7783e-03, -9.9452e-04, -1.1117e-04, 3.8822e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10545315B2/embodiment-10")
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
