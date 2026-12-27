"""US10914919B2/embodiment-6: miniature camera lens, 7 elements, 5.93 mm, f/1.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.93 / 1.83

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.802, None),  # 1: stop
    (1.967, 0.93, (1.534, 55.9)),
    (23.69, 0.05, None),
    (3.674, 0.472, (1.487, 70.2)),
    (-126.425, 0.075, None),  # 5
    (-10.746, 0.178, (1.755, 27.5)),
    (3.095, 0.443, None),
    (70.177, 0.18, (1.669, 19.5)),
    (10.317, 0.349, None),
    (2.633, 0.421, (1.669, 19.5)),  # 10
    (4.015, 0.902, None),
    (9.536, 0.294, (1.755, 27.5)),
    (60.665, 0.652, None),
    (-1.685, 0.373, (1.529, 45.4)),
    (-14.204, 0.25, None),  # 15
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.173, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.18206, -5.0385e-05, 3.3451e-03, -2.1918e-03, 5.8412e-04, -5.0646e-05, 0.0, 0.0),
    3: (23.529, -8.2369e-03, -7.266e-03, 9.4236e-03, -3.1218e-03, 3.7431e-04, 0.0, 0.0),
    4: (-15.019, 2.2467e-02, -2.5431e-02, -6.9536e-03, 2.6764e-02, -1.5292e-02, 3.439e-03, -2.7422e-04),
    5: (90.0, -4.6204e-02, 4.617e-02, -7.2326e-03, -1.7461e-02, 1.2986e-02, -3.9244e-03, 4.5503e-04),
    6: (-61.72, -9.1202e-02, 1.9498e-01, -1.7582e-01, 8.9495e-02, -2.4155e-02, 2.607e-03, 0.0),
    7: (-16.757, 1.7638e-02, 5.5521e-02, -3.1786e-02, -9.3148e-03, 2.871e-02, -8.072e-03, 0.0),
    8: (2.6611, 4.72e-02, -2.238e-01, 2.5627e-01, -1.0974e-01, 1.7724e-02, -2.2628e-04, 0.0),
    9: (-26.063, 6.5643e-02, -2.2127e-01, 2.7089e-01, -1.278e-01, 2.1793e-02, -2.471e-04, 0.0),
    10: (-0.093002, -2.1662e-02, -1.3741e-02, 2.8019e-02, -9.7175e-03, 9.5946e-04, 0.0, 0.0),
    11: (0.33337, -2.5604e-02, 1.0987e-02, -4.1118e-03, 9.8497e-03, -3.1713e-03, 0.0, 0.0),
    12: (-7.7551, -5.4423e-02, -4.9967e-02, 3.8939e-02, -3.2849e-02, 9.5897e-03, -3.1966e-04, 0.0),
    13: (-2.5409, -5.6977e-02, -4.9032e-02, 4.7407e-02, -3.5899e-02, 1.2306e-02, -1.6989e-03, 1.6244e-04),
    14: (-8.0953, -4.1539e-01, 2.9647e-01, -3.9602e-02, -7.4956e-02, 5.0024e-02, -1.2702e-02, 1.1998e-03),
    15: (-26.636, -3.7458e-01, 2.9957e-01, -1.2617e-01, 3.2827e-02, -6.0445e-03, 7.8153e-04, -5.1934e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10914919B2/embodiment-6")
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
