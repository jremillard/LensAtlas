"""US9091836B2/embodiment-2: miniature camera lens, 5 elements, 4.12 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.12 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.406, 0.65, (1.544, 56.1)),  # 1: stop
    (11.651, 0.09, None),
    (4.624, 0.28, (1.632, 23.4)),
    (1.95, 0.37, None),
    (-6.459, 0.33, (1.544, 56.1)),  # 5
    (-2.625, 0.33, None),
    (-1.22, 0.44, (1.635, 24)),
    (-1.419, 0.22, None),
    (3.379, 0.85, (1.544, 56.1)),
    (1.759, 0.21, None),  # 10
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.7, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.1279, 5.285e-03, 1.1e-02, -2.319e-02, 1.87e-02, 1.418e-02, -3.576e-02),
    2: (0.0, -1.403e-01, 3.172e-01, -4.893e-01, 4.199e-01, -2.18e-01, 0.0),
    3: (0.0, -2.361e-01, 4.952e-01, -5.972e-01, 3.879e-01, -1.596e-01, 0.0),
    4: (2.06, -1.456e-01, 2.874e-01, -1.72e-01, 7.661e-03, 7.702e-02, 0.0),
    5: (0.0, -1.194e-01, 4.204e-02, -3.706e-02, 2.576e-01, -1.654e-01, -0.03302),
    6: (0.0, -3.044e-02, 7.503e-03, -1.392e-02, 1.149e-01, -3.098e-02, -0.03233),
    7: (-5.304, -8.453e-02, 3.411e-02, -1.067e-02, 2.377e-02, -2.645e-02, 5.479e-03),
    8: (-4.342, -7.572e-02, 3.027e-02, 9.316e-03, -4.083e-03, -2.132e-03, 6.763e-04),
    9: (-17.56, -1.537e-01, 6.951e-02, -1.396e-02, 1.186e-03, -5.457e-05, 0.0),
    10: (-8.176, -6.808e-02, 1.964e-02, -4.242e-03, 5.018e-04, -2.25e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9091836B2/embodiment-2")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
# From surface 10, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[9:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
