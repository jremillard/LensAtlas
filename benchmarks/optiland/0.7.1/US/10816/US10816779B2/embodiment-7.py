"""US10816779B2/embodiment-7: miniature camera lens, 4 elements, 0.66 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 0.66 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-424.9978, 0.2, (1.62, 60.5)),  # 1
    (0.445, 0.5345, None),
    (0.6862, 0.5882, (1.73, 29)),
    (5.2123, 0.3121, None),
    (INF, 0.0501, None),  # 5: stop
    (-231.0644, 0.2667, (1.5, 69.2)),
    (-1.8361, 0.0545, None),
    (-65.3611, 0.5996, (1.62, 60.5)),
    (-0.8345, 0.1797, None),
    (INF, 0.21, (1.52, 64.2)),  # 10
    (INF, 0.4603, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-10.0, 2.3974e-02, -4.3517e-03, 5.9793e-04, 1.7367e-06),
    2: (-0.8803, -7.8139e-01, 3.7971e-01, -3.4547e-01, 9.5767e-02),
    3: (-0.883, -2.0681e-01, -4.4696e-01, 3.3855e-01, -8.1318e-02),
    4: (0.00000000000000077802, -1.8355e-01, 3.9193e-01, -5.8039e-01, 2.7825e-01),
    7: (-1.7037, -1.8402e+00, 2.1193e+01, -5.4949e+01, 2.8616e+01),
    8: (0.0000000000022171, -2.1734e+00, 1.2391e+01, -2.604e+01, 1.8816e+01),
    9: (0.1117, 9.9263e-02, -8.6777e-02, -3.0331e-01, 1.7638e+00),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10816779B2/embodiment-7")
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
