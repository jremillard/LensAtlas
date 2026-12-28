"""US10451849B2/embodiment-1: miniature camera lens, 7 elements, 3.91 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.91 / 2.15
HALF_FIELD = 37.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.076, None),  # 1: stop
    (2.8782, 0.18, (1.6713, 19.24)),
    (2.0529, 0.128, None),
    (2.302, 0.486, (1.5445, 55.99)),
    (92.7553, 0.08, None),  # 5
    (3.1141, 0.304, (1.6713, 19.24)),
    (3.0935, 0.433, None),
    (7.4165, 0.43, (1.6713, 19.24)),
    (4.521, 0.351, None),
    (-7.8081, 1.049, (1.5352, 56.12)),  # 10
    (-1.0201, 0.02, None),
    (9.1109, 0.227, (1.5352, 56.12)),
    (4.8886, 0.1, None),
    (4.6257, 0.64, (1.729, 54.04)),
    (1.2367, 1.154, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.141, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.58065, -3.139e-02, -3.9353e-03, 6.3925e-03, 2.4985e-03, -8.2761e-03, 5.089e-03, 0.0),
    3: (-1.9155, -1.6241e-02, -4.7202e-03, 2.9494e-03, -3.1796e-04, -8.1258e-03, 3.6433e-03, 0.0),
    4: (-2.7572, -1.1928e-02, -3.2577e-02, -2.8128e-02, -9.0321e-03, 3.0583e-03, -1.5416e-02, 0.0),
    5: (0.0, -6.8491e-02, -2.9891e-02, -1.4301e-02, -5.1874e-03, 2.4872e-03, 1.9787e-03, -2.3217e-03),
    6: (0.0, -5.3283e-04, 6.5571e-03, 3.4846e-03, 3.0371e-04, 5.9385e-03, 2.9116e-03, -1.5925e-03),
    7: (0.0, -1.8727e-03, 9.2362e-03, 5.0383e-03, -3.3228e-03, -6.0808e-03, 1.786e-03, 4.3974e-03),
    8: (-4.2084, -1.098e-01, -1.5205e-02, -8.7272e-03, 9.6686e-03, -2.7435e-03, 5.1447e-03, -5.5125e-03),
    9: (8.6813, -7.3668e-02, -6.6205e-03, 2.1845e-03, 2.3006e-04, -3.955e-04, 0.0, 0.0),
    10: (-11.845, 5.1046e-03, 1.8088e-02, -7.4614e-03, -7.7273e-05, 4.2536e-04, 0.0, 0.0),
    11: (-3.0829, -5.9722e-02, 2.0395e-02, -1.8119e-03, 5.8187e-04, 0.0, 0.0, 0.0),
    12: (6.1107, -2.7938e-02, 1.8261e-03, 1.7122e-04, -1.0516e-05, 0.0, 0.0, 0.0),
    13: (-0.48458, -1.7977e-03, -2.9388e-04, -3.1162e-05, 1.5995e-06, 0.0, 0.0, 0.0),
    14: (-3.81, -1.9877e-03, -4.7599e-06, 4.0631e-06, 2.491e-06, 0.0, 0.0, 0.0),
    15: (-5.8663, -1.2068e-02, 1.8564e-03, -1.8986e-04, 9.1068e-06, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10451849B2/embodiment-1")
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
