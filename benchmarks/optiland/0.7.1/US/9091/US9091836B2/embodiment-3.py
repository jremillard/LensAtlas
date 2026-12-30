"""US9091836B2/embodiment-3: miniature camera lens, 5 elements, 4.21 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.21 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.421, 0.64, (1.544, 56.1)),  # 1: stop
    (4.647, 0.08, None),
    (3.052, 0.25, (1.632, 23.4)),
    (1.803, 0.49, None),
    (-167.85, 0.48, (1.544, 56.1)),  # 5
    (-2.394, 0.16, None),
    (-0.971, 0.36, (1.635, 24)),
    (-1.128, 0.43, None),
    (4.527, 0.67, (1.544, 56.1)),
    (1.673, 0.21, None),  # 10
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.81, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.05367, 8.025e-03, 1.514e-02, 3.207e-03, -7.845e-03, 1.837e-02, 0.0),
    2: (0.0, -1.984e-01, 3.673e-01, -4.48e-01, 4.132e-01, -1.994e-01, 0.0),
    3: (0.0, -3.32e-01, 4.807e-01, -4.276e-01, 2.646e-01, -1.515e-01, 0.0),
    4: (2.336, -1.899e-01, 2.28e-01, -8.781e-02, -8.228e-02, 3.671e-02, 0.0),
    5: (0.0, -7.394e-02, 2.007e-02, -1.709e-01, 2.681e-01, -1.298e-01, 0.0),
    6: (0.0, 5.194e-02, -2.272e-02, -4.804e-02, 8.263e-02, -3.874e-02, 0.0),
    7: (-3.411, 4.881e-02, 6.94e-02, -3.097e-02, 1.16e-02, -2.132e-02, 8.095e-03),
    8: (-3.459, -1.721e-04, 4.079e-02, 4.433e-03, 6.632e-03, -2.549e-03, 1.346e-03),
    9: (-17.56, -1.367e-01, 4.374e-02, -6.467e-03, 4.294e-04, -7.727e-07, 0.0),
    10: (-8.176, -6.509e-02, 1.73e-02, -3.737e-03, 4.503e-04, -3.085e-05, 8.626e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9091836B2/embodiment-3")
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
