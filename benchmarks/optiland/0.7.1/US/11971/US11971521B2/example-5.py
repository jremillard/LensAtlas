"""Miniature camera lens, 4 elements, 1.78 mm, f/1.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.09  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-24.1119, 0.69298, -5.467, 28.499, -108.88, 286.14, -503.17, 565.86, -369.91, 107.44),
    3: (-6.5501, 0.15562, -2.0331, 11.861, -57.7, 188.68, -400.74, 519.86, -372.74, 113.81),
    4: (-21.0715, 0.47824, -2.2518, 7.2487, -16.553, 13.194, 32.668, -107.08, 116.11, -44.085),
    5: (2.1947, -0.18422, 0.7009, -4.2121, 14.244, -31.049, 42.572, -34.818, 15.334, -2.7493),
    6: (-2.5662, -0.0011458, -1.2761, 5.2697, -13.598, 24.424, -27.466, 18.212, -6.5135, 0.9695),
    7: (-14.0352, -1.6945, 7.0638, -21.474, 45.433, -64.323, 60.172, -35.808, 12.256, -1.8271),
    8: (-5.5638, 0.10915, -0.33736, 0.0022921, 1.5989, -4.7612, 7.0327, -5.83, 2.5762, -0.47652),
    9: (-0.6087, -0.30313, -0.33438, 1.3986, -2.6731, 2.9894, -2.0541, 0.84638, -0.19072, 0.017823),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.0842, None),  # 1
    (1.41, 0.1878, 1.53),
    (1.0307, 0.1053, None),
    (1.6012, 0.772, 1.63),
    (-2.5644, 0.2152, None),  # 5
    (-0.8933, 0.4737, 1.53),
    (-0.9377, 0.03, None),
    (1.0052, 0.4061, 1.63),
    (0.9236, 0.423, None),
    (INF, 0.25, 1.51),  # 10
    (INF, 0.2837, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US11971521B2/example-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
print(json.dumps(out))
