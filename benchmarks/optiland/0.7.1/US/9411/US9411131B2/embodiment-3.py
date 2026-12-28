"""US9411131B2/embodiment-3: miniature camera lens, 6 elements, 3.41 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.41 / 1.8
HALF_FIELD = 35.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.97426, 0.496431, (1.565, 58)),  # 1
    (-6.15514, 0.05, None),
    (INF, 0.002361, None),  # 3: stop
    (2.04468, 0.324758, (1.565, 54.5)),
    (1.93884, 0.615634, None),  # 5
    (-3.22426, 0.3, (1.607, 26.6)),
    (6.42088, 0.05, None),
    (4.5411, 1.1937, (1.565, 58)),
    (-10.4719, 0.162917, None),
    (-12.8231, 0.724083, (1.565, 58)),  # 10
    (-1.13294, 0.05, None),
    (2.69118, 0.688028, (1.565, 54.5)),
    (0.92239, 0.6, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.534576, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (17.21715, 9.49691e-04, -1.2844e-02, -4.01831e-03, 1.43968e-03, 0.0, 0.0),
    2: (-1.163963, 1.99939e-02, -8.34662e-03, -8.73713e-03, 7.21924e-03, 0.0, 0.0),
    4: (-6.508204, 1.55525e-02, 1.98405e-03, -1.60859e-02, 1.65413e-02, 0.0, 0.0),
    5: (-7.148286, -2.75884e-02, -3.71821e-02, 1.87766e-03, -6.39579e-03, 0.0, 0.0),
    6: (3.84376, -5.25772e-02, -7.7788e-02, 1.98523e-02, -3.59274e-02, 0.0, 0.0),
    7: (-33.691666, -4.31395e-03, -1.03052e-02, 2.44174e-03, 3.47042e-05, 0.0, 0.0),
    8: (-34.864589, 8.70535e-03, 4.28171e-03, -1.90627e-03, 1.30895e-04, 7.70838e-04, -1.91247e-04),
    9: (28.303501, -3.66696e-02, -3.23338e-03, 7.22243e-05, 1.2796e-04, -3.36043e-05, 2.20027e-05),
    10: (25.617079, -2.78838e-03, 3.07224e-03, -2.75941e-03, -6.73084e-04, 0.0, 0.0),
    11: (-2.655519, -1.61932e-02, 7.05722e-03, 7.14135e-04, -2.92983e-04, -8.16052e-05, 4.33474e-06),
    12: (-20.157262, -2.38904e-02, -6.09639e-03, 1.75471e-03, 2.59934e-04, 2.78226e-05, -2.84058e-06),
    13: (-3.95828, -4.40998e-02, 1.05125e-02, -2.40215e-03, 1.21236e-04, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9411131B2/embodiment-3")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
