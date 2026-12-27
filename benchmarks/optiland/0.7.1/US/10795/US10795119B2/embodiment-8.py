"""US10795119B2/embodiment-8: wide-angle lens, 6 elements, 2.35 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.35 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-124.522, 0.25, (1.545, 56.1)),  # 1
    (1.834, 0.727, None),
    (INF, -0.06, None),  # 3: stop
    (2.67, 0.91, (1.545, 56.1)),
    (-2.067, 0.124, None),  # 5
    (5.364, 0.23, (1.639, 23.5)),
    (2.219, 0.182, None),
    (4.054, 0.58, (1.544, 56)),
    (17.811, 0.386, None),
    (9.901, 0.826, (1.544, 56)),  # 10
    (-1.493, 0.15, None),
    (2.114, 0.496, (1.66, 20.4)),
    (0.923, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.671, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.0, 3.7288e-01, -4.9515e-01, 5.4889e-01, -4.3304e-01, 2.0605e-01, -5.2796e-02, 5.5635e-03, 0.0, 0.0),
    2: (-1.2428, 5.8438e-01, -5.941e-01, 1.0715e+00, -9.4593e-01, 4.1411e-01, -7.4375e-02, 0.0, 0.0, 0.0),
    4: (3.8169, -2.5187e-02, 1.0479e-01, -5.8606e-01, 7.3104e-01, 1.9608e-01, -9.8731e-01, 0.0, 0.0, 0.0),
    5: (1.4515, -1.3547e-01, 2.0324e-01, -3.7934e-01, 2.4063e-01, 1.0876e-01, -1.9231e-01, 0.0, 0.0, 0.0),
    6: (-0.0000000000000071201, -3.5104e-01, 5.5592e-01, -8.8343e-01, 6.414e-01, -1.0563e-01, -9.0333e-02, 0.0, 0.0, 0.0),
    7: (-1.0, -3.2649e-01, 5.7208e-01, -7.6217e-01, 6.4254e-01, -2.9004e-01, 5.2182e-02, 0.0, 0.0, 0.0),
    8: (-12.304, -1.6081e-01, 1.4073e-01, -7.407e-02, 3.2706e-02, 2.3538e-03, -8.7807e-03, 2.0776e-03, 0.0, 0.0),
    9: (-90.0, -1.3669e-01, 1.0455e-02, -3.6564e-02, 4.7146e-02, -1.8596e-02, 4.2608e-03, -5.4603e-04, 0.0, 0.0),
    10: (-82.417, 5.4433e-02, -8.7897e-02, 9.3126e-02, -1.1445e-01, 7.1684e-02, -2.0294e-02, 2.0851e-03, 0.0, 0.0),
    11: (-1.1718, 2.4976e-01, -3.4625e-01, 4.8474e-01, -4.4696e-01, 2.4078e-01, -7.6706e-02, 1.426e-02, -1.4151e-03, 5.538e-05),
    12: (-2.1538, -1.0841e-01, -2.136e-01, 3.3184e-01, -2.3093e-01, 8.5765e-02, -1.7952e-02, 2.1135e-03, -1.2997e-04, 3.2327e-06),
    13: (-1.0484, -4.3841e-01, 2.7635e-01, -1.267e-01, 4.0098e-02, -8.6938e-03, 1.2636e-03, -1.1725e-04, 6.2484e-06, -1.4466e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10795119B2/embodiment-8")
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
