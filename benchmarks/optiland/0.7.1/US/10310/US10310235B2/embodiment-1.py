"""US10310235B2/embodiment-1: miniature camera lens, 5 elements, 5.915 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.915 / 2.7
HALF_FIELD = 23.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.45, None),  # 1: stop
    (1.46909, 0.724, (1.5439, 55.95)),
    (-97.87351, 0.066, None),
    (-54.22629, 0.22, (1.6614, 20.41)),
    (2.88111, 0.692, None),  # 5
    (4.96792, 0.264, (1.6614, 20.41)),
    (9.93591, 0.664, None),
    (3142.98484, 0.232, (1.5352, 56.12)),
    (4.10777, 1.026, None),
    (-5.22644, 0.587, (1.5439, 55.95)),  # 10
    (-25.84008, 0.3, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.335, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.0086735, -1.2323e-02, 1.7536e-02, -2.4178e-02, 2.0821e-02, -3.6587e-03, -2.0911e-03, -1.1989e-03),
    3: (0.0, 2.4401e-02, 3.0419e-03, 3.2671e-02, -1.441e-02, -1.2145e-02, -2.0625e-02, 1.6008e-02),
    4: (0.0, 4.3728e-02, 1.1274e-02, 1.3265e-02, -1.0678e-02, -1.0656e-02, -9.7015e-03, 1.2257e-02),
    5: (5.7602, -1.0598e-04, 5.9892e-02, -3.5666e-02, -7.2355e-02, 5.6554e-02, 1.2063e-01, -9.0166e-02),
    6: (-11.993, -1.9557e-02, -2.2789e-03, 1.63e-03, 2.1511e-02, 1.7155e-02, 1.2232e-02, -1.8655e-02),
    7: (-129.41, -3.3575e-02, 2.3319e-02, -5.0653e-02, 5.5157e-02, 4.6685e-02, -3.553e-02, 5.0137e-03),
    8: (-287140000.0, -2.9209e-01, 1.7166e-02, 9.3567e-03, -1.1947e-02, 4.3915e-02, -1.7831e-02, -7.3727e-03),
    9: (-31.272, -1.7418e-01, 4.2926e-02, 2.0269e-02, 1.828e-03, -7.3373e-03, 1.8159e-03, -1.8007e-04),
    10: (4.0691, -5.4363e-02, 1.5829e-02, -1.4295e-03, -5.2179e-04, 1.9064e-04, 5.3442e-05, -1.5122e-05),
    11: (-726.65, -8.6713e-02, 2.1476e-02, -5.2977e-03, 8.5595e-04, -8.9084e-06, -5.5188e-05, 9.428e-06),
}  # fmt: skip

ELEMENTS = {2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310235B2/embodiment-1")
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
