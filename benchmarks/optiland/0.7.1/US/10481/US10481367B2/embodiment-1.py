"""US10481367B2/embodiment-1: miniature camera lens, 7 elements, 3.968 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.968 / 2.1
HALF_FIELD = 37.47

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.076, None),  # 1: stop
    (3.117, 0.18, (1.7225, 29.23)),
    (2.255, 0.102, None),
    (2.954, 0.596, (1.5445, 55.99)),
    (-11.951, 0.03, None),  # 5
    (7.641, 0.235, (1.7225, 29.23)),
    (6.539, 0.421, None),
    (12.26, 0.456, (1.6713, 19.24)),
    (4.637, 0.343, None),
    (-13.168, 1.049, (1.5352, 56.12)),  # 10
    (-1.119, 0.02, None),
    (7.552, 0.509, (1.5352, 56.12)),
    (4.682, 0.2, None),
    (6.3, 0.377, (1.5352, 56.12)),
    (1.327, 1.154, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.422, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.6692, -2.4255e-02, -3.3436e-03, 6.544e-03, 4.2615e-03, -3.8966e-03, 7.2211e-04, 0.0),
    3: (-1.4268, -1.2466e-02, -3.1986e-03, 1.3555e-02, 8.624e-03, -6.071e-03, 4.6179e-03, 0.0),
    4: (-6.4467, -1.6876e-02, -2.0623e-02, -2.1594e-02, 1.8682e-03, 1.3175e-02, -1.5437e-02, 0.0),
    5: (115.5, -7.1009e-02, -1.4401e-02, -9.9262e-03, 1.0345e-03, 1.7977e-03, -3.942e-03, 6.2527e-05),
    6: (0.0, -5.085e-03, 4.5555e-03, 3.7343e-03, -5.733e-03, -9.5981e-04, -1.4477e-04, -1.2063e-04),
    7: (0.0, -2.492e-03, 9.6172e-03, 2.4028e-03, -1.737e-03, -3.5765e-03, 3.4445e-04, -6.5665e-04),
    8: (-4.188, -1.1042e-01, -1.1134e-02, -8.0625e-03, 9.5952e-03, 6.7476e-03, 4.0205e-04, -2.317e-03),
    9: (7.9219, -7.3e-02, -6.3342e-03, -6.4979e-04, -8.6329e-04, 2.8712e-04, 0.0, 0.0),
    10: (4.9695, -1.5606e-03, 1.5058e-02, -8.8227e-03, -1.2237e-04, 4.6762e-04, 0.0, 0.0),
    11: (-2.8188, -6.7175e-02, 1.8853e-02, -2.0632e-03, 6.3721e-04, 0.0, 0.0, 0.0),
    12: (8.2813, -2.1325e-02, 1.8423e-03, 6.3001e-05, -3.5086e-05, 0.0, 0.0, 0.0),
    13: (-1.1123, -1.9188e-03, -8.2591e-05, -4.847e-06, 1.1332e-06, 0.0, 0.0, 0.0),
    14: (-0.23567, 2.9636e-04, -2.0656e-04, -1.2616e-05, 3.4871e-07, 0.0, 0.0, 0.0),
    15: (-5.173, -1.0435e-02, 1.926e-03, -2.1389e-04, 7.9717e-06, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10481367B2/embodiment-1")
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
