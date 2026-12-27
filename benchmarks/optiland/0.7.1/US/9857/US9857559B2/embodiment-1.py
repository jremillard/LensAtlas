"""US9857559B2/embodiment-1: miniature camera lens, 6 elements, 5.96 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.96 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.52, None),  # 1: stop
    (1.47, 0.724, (1.544, 55.9)),
    (10.314, 0.04, None),
    (13.861, 0.23, (1.64, 23.3)),
    (2.225, 0.213, None),  # 5
    (2.184, 0.367, (1.544, 55.9)),
    (3.808, 0.416, None),
    (-5.078, 0.282, (1.64, 23.3)),
    (-2.763, 0.082, None),
    (2.661, 0.25, (1.544, 55.9)),  # 10
    (1.218, 1.469, None),
    (-2.55, 0.564, (1.544, 55.9)),
    (-5.49, 0.2, None),
    (INF, 0.248, (1.517, 64.2)),
    (INF, 0.247, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.1946, -7.1745e-03, -1.3657e-02, 4.2785e-02, -8.969e-02, 7.9306e-02, -2.9319e-02),
    3: (50.0, -8.4996e-02, 1.369e-01, -4.739e-02, -1.5905e-01, 1.9358e-01, -6.5167e-02),
    4: (-16.068, -1.716e-01, 3.6558e-01, -2.9545e-01, -3.5146e-03, 1.6061e-01, -6.4322e-02),
    5: (-13.294, -5.6189e-02, 2.4124e-01, -1.9055e-01, 5.9696e-02, 3.7867e-02, 3.3392e-02),
    6: (-9.1291, -8.596e-02, 6.8717e-03, -9.9892e-03, 6.7751e-02, -3.6768e-02, 3.3756e-02),
    7: (-1.8655, -6.9795e-02, -7.805e-02, 4.9883e-02, 6.0343e-03, -2.8121e-02, 6.8361e-03),
    8: (12.565, 1.4312e-01, -4.1327e-01, 4.0174e-01, -4.578e-01, 1.0455e-01, 4.1473e-02),
    9: (1.3525, 1.2711e-01, -2.5818e-01, 1.0637e-01, -8.4257e-02, 2.5202e-02, 1.9252e-02),
    10: (-50.0, -2.5156e-01, 1.1497e-01, -5.8806e-02, 1.4106e-02, 2.0375e-02, -2.2911e-02),
    11: (-8.6049, -5.9708e-02, 6.3295e-02, 2.627e-02, -3.54e-02, 1.0639e-03, 4.0078e-03),
    12: (-1.0, -8.3429e-02, 2.6635e-02, -8.8252e-04, 6.069e-04, 1.0922e-04, -8.3472e-05),
    13: (3.1952, -1.4058e-01, 4.6297e-02, -7.5781e-03, -1.3933e-04, 1.0766e-04, -3.3106e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9857559B2/embodiment-1")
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
