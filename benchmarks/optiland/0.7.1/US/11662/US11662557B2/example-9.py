"""US11662557B2/example-9: miniature camera lens, 5 elements, 4.11 mm, f/1.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.11 / 1.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.3386, 0.5495, (1.633, 20.4)),  # 1
    (2.3251, 0.2848, None),
    (INF, -0.0079, None),  # 3: stop
    (1.7089, 0.6762, (1.633, 20.4)),
    (2.9241, 0.7756, None),  # 5
    (-21.2083, 0.5351, (1.633, 20.4)),
    (-4.0342, 0.6204, None),
    (-0.9956, 0.7705, (1.633, 20.4)),
    (-1.4222, 0.1419, None),
    (3.5602, 2.0, (1.633, 20.4)),  # 10
    (-200.0, 0.6669, None),
    (INF, 0.252, (1.517, 64.2)),
    (INF, 0.7148, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-2.7763, -1.8854e-02, 1.7907e-02, -8.1682e-03, 2.2052e-03, -3.24e-04, 1.5419e-05, 0.0, 0.0, 0.0),
    2: (-11.5633, -1.8476e-02, 3.5539e-03, -8.7047e-05, -3.0658e-04, 3.587e-05, 0.0, 0.0, 0.0, 0.0),
    4: (-8.2953, 1.0381e-01, -1.5663e-01, 1.5568e-01, -1.1537e-01, 5.6129e-02, -1.6763e-02, 2.7696e-03, -1.9317e-04, 0.0),
    5: (-0.2578, -7.1605e-03, -2.7545e-02, 2.217e-02, -2.4559e-02, 1.6936e-02, -6.7604e-03, 1.5145e-03, -1.7184e-04, 7.2871e-06),
    6: (-31.9907, -1.0258e-02, -2.8397e-02, 1.7199e-02, -5.3161e-03, -4.6221e-03, 3.7041e-03, -8.9554e-04, 7.3086e-05, 0.0),
    7: (0.0, -2.1013e-03, -2.165e-02, -2.2111e-03, 1.9902e-02, -2.0348e-02, 9.9354e-03, -2.5321e-03, 3.2435e-04, -1.6531e-05),
    8: (-1.0, 1.1492e-01, -1.0544e-01, 6.707e-02, -2.8736e-02, 8.6246e-03, -1.6901e-03, 1.9266e-04, -1.073e-05, 1.8682e-07),
    9: (-0.9098, 7.8699e-02, -3.3731e-02, -8.8176e-03, 1.7972e-02, -9.3234e-03, 2.577e-03, -4.1129e-04, 3.5938e-05, -1.3367e-06),
    10: (-1.0173, 3.7312e-02, -3.4777e-02, 1.5622e-02, -4.2561e-03, 7.3022e-04, -7.8751e-05, 5.1293e-06, -1.8325e-07, 2.7485e-09),
    11: (99.0, 1.6513e-02, -8.3794e-03, 3.3351e-03, -9.6682e-04, 1.8004e-04, -2.1082e-05, 1.4862e-06, -5.7201e-08, 9.1809e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11662557B2/example-9")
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
