"""US10627607B2/embodiment-6: miniature camera lens, 8 elements, 3.11 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 3.11 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.809, 2.391, (1.8042, 46.5)),  # 1
    (4.801, 2.009, None),
    (-87.269, 1.735, (1.5441, 56.09)),
    (5.106, 1.159, None),
    (6.017, 2.19, (1.741, 52.6)),  # 5
    (-11.426, 1.251, None),
    (3.226, 1.528, (1.5441, 56.09)),
    (8.088, 0.13, None),
    (INF, 0.107, None),  # 9: stop
    (7.733, 0.728, (1.5441, 56.09)),  # 10
    (-2.576, 0.05, None),
    (-2.68, 0.348, (1.65038, 21.52)),
    (57.409, 0.306, None),
    (10.337, 1.27, (1.5348, 55.71)),
    (-3.876, 0.064, None),  # 15
    (8.472, 0.696, (1.5348, 55.71)),
    (1.748, 0.4, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.565, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-1.0, 6.2951e-03, -3.7676e-04, 1.3023e-05, -3.3368e-07, 5.1578e-09),
    4: (-0.5384, 9.5937e-03, -3.8143e-05, -8.1462e-05, 6.0332e-06, -1.4271e-07),
    7: (0.0, -3.6287e-03, -1.7282e-03, -2.4939e-04, 0.0, 0.0),
    8: (12.1635, -4.9529e-02, -9.3333e-03, 1.1078e-03, 1.4698e-02, 0.0),
    10: (-24.8165, -4.3184e-02, -1.8757e-02, -4.6832e-03, 2.7093e-02, 0.0),
    11: (3.1376, -9.3208e-03, -4.8642e-02, 1.8585e-02, 1.6812e-02, 0.0),
    12: (0.0, -2.2433e-02, -5.2885e-02, 4.9619e-02, -2.4529e-02, 0.0),
    13: (0.0, -2.2531e-02, 1.7827e-02, -4.8723e-03, 0.0, 0.0),
    14: (2.5926, -1.7835e-02, -9.4924e-03, 2.6271e-03, 0.0, 0.0),
    15: (-50.0, 3.0216e-03, -1.1901e-02, 2.1532e-03, -1.3132e-04, 0.0),
    16: (0.0, -6.336e-02, 1.3607e-03, 2.1444e-03, -2.7966e-04, 0.0),
    17: (-8.5736, -2.9837e-02, 3.5235e-03, -2.1992e-04, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10627607B2/embodiment-6")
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
# From surface 17, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[16:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
