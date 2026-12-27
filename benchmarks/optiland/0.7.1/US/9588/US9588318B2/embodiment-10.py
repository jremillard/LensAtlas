"""US9588318B2/embodiment-10: miniature camera lens, 6 elements, 4.66 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.66 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.317, None),  # 1: stop
    (1.7, 0.553, (1.544, 55.9)),
    (43.284, 0.032, None),
    (7.549, 0.23, (1.639, 23.5)),
    (2.697, 0.415, None),  # 5
    (-16.108, 0.485, (1.544, 55.9)),
    (-11.294, 0.382, None),
    (23.836, 0.289, (1.639, 23.5)),
    (19.983, 0.339, None),
    (10.875, 0.4, (1.544, 55.9)),  # 10
    (5.127, 0.206, None),
    (2.041, 1.124, (1.535, 55.7)),
    (1.702, 0.5, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.416, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (0.44411, -1.3911e-02, 6.9754e-02, -3.0106e-01, 6.7989e-01, -8.8599e-01, 6.1012e-01, -1.7748e-01, 0.0),
    3: (-1.0, -9.4652e-02, 2.8297e-01, -4.2073e-01, 2.8274e-01, 3.5007e-02, -1.7112e-01, 6.1725e-02, 0.0),
    4: (-17.334, -1.4528e-01, 3.875e-01, -5.5951e-01, 4.4601e-01, -3.8418e-02, -1.9522e-01, 9.0608e-02, 0.0),
    5: (-16.789, 4.3517e-02, 4.885e-02, -5.6184e-02, 7.6282e-02, -5.8146e-02, 5.993e-02, -2.6765e-02, 0.0),
    6: (-56.311, -6.3227e-02, 5.0305e-02, -2.3062e-01, 5.0366e-01, -6.4243e-01, 4.4687e-01, -1.193e-01, 0.0),
    7: (3.4231, -5.5704e-02, 6.6542e-02, -1.4061e-01, 1.4565e-01, -8.363e-02, 2.5897e-02, -1.7466e-03, 0.0),
    8: (-10.0, -7.0505e-02, 7.533e-02, -8.5283e-02, 4.8368e-02, -1.0026e-02, -5.7603e-03, 3.9272e-03, -6.81e-04),
    9: (-8.4921, -4.2335e-04, -8.4903e-02, 9.5508e-02, -5.8853e-02, 2.0732e-02, -3.8166e-03, 2.7995e-04, 0.0),
    10: (-12.399, 2.0324e-01, -2.6594e-01, 1.7665e-01, -7.8583e-02, 2.1009e-02, -3.0104e-03, 1.786e-04, 0.0),
    11: (-86.018, 8.1978e-02, -7.9916e-02, 3.3811e-02, -1.0324e-02, 2.0949e-03, -2.3958e-04, 1.147e-05, 0.0),
    12: (-1.5897, -2.2383e-01, 8.7011e-02, -1.9172e-02, 2.6248e-03, -2.1966e-04, 1.0305e-05, -2.0835e-07, 0.0),
    13: (-3.5936, -8.3422e-02, 2.6505e-02, -5.6544e-03, 7.8744e-04, -6.878e-05, 3.3706e-06, -6.9739e-08, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9588318B2/embodiment-10")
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
