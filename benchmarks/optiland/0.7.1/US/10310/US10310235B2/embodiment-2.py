"""US10310235B2/embodiment-2: miniature camera lens, 5 elements, 5.903 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.903 / 2.6
HALF_FIELD = 23.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.5, None),  # 1: stop
    (1.46993, 0.737, (1.5439, 55.95)),
    (-98.45632, 0.063, None),
    (-57.96307, 0.223, (1.6614, 20.41)),
    (2.87393, 0.689, None),  # 5
    (4.98697, 0.259, (1.6614, 20.41)),
    (9.79851, 0.665, None),
    (-900.89018, 0.233, (1.5352, 56.12)),
    (4.1913, 1.027, None),
    (-5.22271, 0.588, (1.5439, 55.95)),  # 10
    (-27.56097, 0.3, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.326, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.011436, -1.3163e-02, 1.7579e-02, -2.3871e-02, 2.1109e-02, -3.4973e-03, -2.0513e-03, -1.2363e-03),
    3: (0.0, 2.4519e-02, 3.433e-03, 3.3228e-02, -1.3965e-02, -1.1899e-02, -2.054e-02, 1.5998e-02),
    4: (0.0, 4.4119e-02, 1.127e-02, 1.3162e-02, -1.058e-02, -1.0368e-02, -9.3558e-03, 1.2552e-02),
    5: (5.8105, -8.3275e-04, 6.0402e-02, -3.5153e-02, -7.2855e-02, 5.5462e-02, 1.205e-01, -8.7796e-02),
    6: (-12.778, -1.9899e-02, -1.883e-03, 2.2533e-03, 2.2205e-02, 1.7718e-02, 1.2573e-02, -1.864e-02),
    7: (-134.34, -3.407e-02, 2.29e-02, -5.0328e-02, 5.5876e-02, 4.727e-02, -3.529e-02, 4.9808e-03),
    8: (-79830000.0, -2.912e-01, 1.759e-02, 9.4376e-03, -1.2225e-02, 4.3408e-02, -1.8149e-02, -7.3863e-03),
    9: (-31.306, -1.7406e-01, 4.2946e-02, 2.0257e-02, 1.8057e-03, -7.3572e-03, 1.8129e-03, -1.7198e-04),
    10: (4.0844, -5.4373e-02, 1.5824e-02, -1.4311e-03, -5.2212e-04, 1.9064e-04, 5.3495e-05, -1.5082e-05),
    11: (-755.24, -8.6772e-02, 2.1463e-02, -5.2992e-03, 8.5587e-04, -8.9638e-06, -5.519e-05, 9.4257e-06),
}  # fmt: skip

ELEMENTS = {2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310235B2/embodiment-2")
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
