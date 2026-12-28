"""US10598894B2/embodiment-3: miniature camera lens, 7 elements, 3.895 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.895 / 2.05
HALF_FIELD = 37.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.01, None),  # 1: stop
    (27.2624, 0.18, (1.6713, 19.24)),
    (2.8054, 0.14, None),
    (2.7601, 0.611, (1.5445, 55.99)),
    (-9.8086, 0.03, None),  # 5
    (1.7095, 0.304, (1.6713, 19.24)),
    (2.4206, 0.881, None),
    (14.1437, 0.32, (1.6713, 19.24)),
    (4.4638, 0.351, None),
    (-7.7146, 1.049, (1.729, 54.04)),  # 10
    (-1.1159, 0.02, None),
    (8.45, 0.174, (1.5352, 56.12)),
    (3.2771, 0.2, None),
    (5.5772, 0.22, (1.5352, 56.12)),
    (1.0746, 1.154, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.468, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3498.9, -3.8798e-02, 1.8294e-02, 1.1962e-02, -2.5655e-03, -6.2564e-03, 2.5841e-03, 0.0),
    3: (-11.077, -2.8363e-02, 5.6588e-03, 2.0841e-02, 1.7578e-02, -1.4284e-02, 8.177e-03, 0.0),
    4: (-3.0848, -3.0511e-02, -6.7467e-02, 9.1228e-03, 1.7736e-02, 8.1016e-03, -1.08e-02, 0.0),
    5: (73.025, -7.1908e-02, -2.5849e-02, 6.6742e-03, 8.9617e-03, -3.0642e-03, -6.0309e-03, 2.3928e-03),
    6: (0.0, -2.1809e-02, 9.6141e-03, 1.763e-03, 1.0185e-03, 3.4579e-03, -8.6613e-04, -2.9985e-04),
    7: (0.0, 3.8226e-02, -1.8189e-02, 6.3346e-03, 3.1789e-03, -9.4332e-04, 2.3328e-03, -9.4084e-04),
    8: (-375.53, -1.2036e-01, -1.8627e-02, -1.6089e-02, 8.7383e-03, 6.2207e-03, 3.2199e-04, -2.5139e-03),
    9: (8.1778, -7.3643e-02, -3.2819e-03, 1.4871e-03, -8.9887e-04, 1.6899e-04, 0.0, 0.0),
    10: (-27.48, -1.7637e-05, 1.8023e-02, -8.119e-03, 5.0689e-05, 3.2134e-04, 0.0, 0.0),
    11: (-4.1191, -6.557e-02, 2.0397e-02, -2.511e-03, 3.4544e-04, 0.0, 0.0, 0.0),
    12: (9.5616, -1.7707e-02, 2.3129e-03, 2.03e-04, -4.5283e-05, 0.0, 0.0, 0.0),
    13: (-1.9151, -3.7549e-03, -2.237e-04, -1.0596e-05, 1.4854e-06, 0.0, 0.0, 0.0),
    14: (-1.3987, -1.7703e-04, -1.2142e-04, 2.6228e-06, -1.9262e-06, 0.0, 0.0, 0.0),
    15: (-5.969, -8.902e-03, 2.0306e-03, -2.1207e-04, 1.0549e-05, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10598894B2/embodiment-3")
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
