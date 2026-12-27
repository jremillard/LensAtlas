"""US10295785B2/embodiment-2: miniature camera lens, 7 elements, 6.229 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.229 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.537, None),  # 1: stop
    (6.268457923, 0.503, (1.565, 54.5)),
    (8.862321202, 0.164, None),
    (3.994301038, 0.382, (1.661, 20.4)),
    (4.463681413, 0.761, None),  # 5
    (-13.64608723, 0.795, (1.565, 58)),
    (-4.693818346, 0.189, None),
    (189.2066509, 0.635, (1.661, 20.4)),
    (16.14774376, 0.215, None),
    (-6.596723411, 2.432, (1.565, 58)),  # 10
    (-3.536832972, 0.061, None),
    (-3.154411796, 1.669, (1.565, 58)),
    (-2.377478138, 0.05, None),
    (2.54248268, 1.112, (1.661, 20.4)),
    (1.478713678, 1.0, None),  # 15
    (INF, 0.2, (1.517, 64.2)),
    (INF, 1.812, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (5.603552, 7.771509e-04, -4.284622e-04, 7.835291e-05, -1.236338e-05),
    3: (12.74031, -1.089563e-02, 2.029721e-03, -2.927208e-04, 7.471154e-06),
    4: (-0.4931743, -1.767131e-02, -9.913144e-05, 1.018247e-04, -2.190782e-05),
    5: (1.686916, -1.147187e-02, -2.569835e-03, 4.415581e-04, -5.371533e-05),
    6: (26.5044, 1.405912e-03, -1.501999e-03, 2.705469e-04, -5.095609e-05),
    7: (-1.144696, -3.954969e-03, -1.411451e-04, -4.645887e-05, -1.240304e-05),
    8: (50.0, -1.931298e-02, -4.187088e-04, 6.708703e-05, -2.856275e-05),
    9: (20.55089, -1.173428e-02, 3.019967e-04, 1.232577e-05, -1.543451e-06),
    10: (-2.341194, 6.006689e-03, -1.70085e-04, -9.717589e-07, 1.457493e-07),
    11: (-8.571104, -4.31907e-03, 2.018706e-04, 1.595419e-06, -3.834201e-07),
    12: (-10.12573, -4.37107e-03, 1.556176e-04, 9.505758e-06, -7.078334e-07),
    13: (-2.510254, -3.533137e-03, -7.46275e-06, -7.412819e-08, 2.331354e-07),
    14: (-5.181901, -2.030329e-03, -6.328541e-05, 1.745298e-06, -2.685927e-08),
    15: (-3.091851, -2.563047e-03, 5.575426e-05, -9.0861e-07, 4.077115e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10295785B2/embodiment-2")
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
