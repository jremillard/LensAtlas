"""US9667847B2/embodiment-7: miniature camera lens, 4 elements, 3.85 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.85 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.445, None),  # 1: stop
    (1.205, 0.877, (1.507, 56.8)),
    (-5.55, 0.069, None),
    (3.065, 0.271, (1.615, 23.4)),
    (1.013, 0.934, None),  # 5
    (-11.641, 0.372, (1.615, 23.4)),
    (-1.66, 0.103, None),
    (-1.377, 0.28, (1.507, 56.8)),
    (-32.019, 0.3, None),
    (INF, 0.145, (1.51, 64.2)),  # 10
    (INF, 0.509, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.5167, 1.62e-01, 2.0106e-02, -1.5659e-01, 3.1322e-01, -2.524e-01, 7.8877e-02),
    3: (-22.348, 2.3265e-02, 2.01e-01, -6.5813e-01, 1.1279e+00, -1.0198e+00, 3.6369e-01),
    4: (-46.627, -8.9051e-02, 2.6032e-01, -4.5243e-01, 3.9884e-01, -2.0985e-03, -2.1207e-01),
    5: (-1.8677, -1.3686e-01, 3.5708e-01, 1.6225e+00, -8.2526e+00, 1.6497e+01, -1.1198e+01),
    6: (49.572, -2.5274e-01, 7.2733e-01, -3.8339e+00, 9.3446e+00, -1.3101e+01, 7.2815e+00),
    7: (1.3239, -1.1038e-01, 1.284e+00, -5.1768e+00, 1.0467e+01, -1.0463e+01, 4.0852e+00),
    8: (0.72677, -7.2818e-02, 8.8289e-01, -3.519e+00, 7.5895e+00, -7.2937e+00, 2.5757e+00),
    9: (49.609, -1.6896e-01, -1.038e-01, 3.2898e-01, -4.2827e-01, 2.9504e-01, -9.1568e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9667847B2/embodiment-7")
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
# From surface 9, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[8:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
