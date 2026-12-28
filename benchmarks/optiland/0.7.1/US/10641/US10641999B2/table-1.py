"""US10641999B2/table-1: wide-angle lens, 6 elements, 1.945 mm, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.945 / 2.44
HALF_FIELD = 72.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.84645, 0.233, (1.5352, 56.12)),  # 1
    (4.20768, 0.273, None),
    (-3.29815, 0.319, (1.6397, 23.53)),
    (-2.74722, 0.028, None),
    (INF, 0.02, None),  # 5: stop
    (3.77352, 0.506, (1.5441, 56.12)),
    (-1.17816, 0.228, None),
    (-0.85646, 0.213, (1.6397, 23.53)),
    (-2.92052, 0.046, None),
    (-4.54732, 0.919, (1.5352, 56.12)),  # 10
    (-0.5891, 0.049, None),
    (1.37703, 0.339, (1.5352, 56.12)),
    (0.48711, 0.6, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.346, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (19.49, 1.2481e-01, -7.2806e-02, -5.639e-02, 1.9862e-02, 0.0, 0.0, 0.0),
    2: (21.949, 1.8199e-01, -6.3936e-02, -3.6258e-01, -2.8811e-02, 0.0, 0.0, 0.0),
    3: (0.0, -2.1713e-02, -8.1091e-02, 1.4306e-01, -2.7134e-01, 0.0, 0.0, 0.0),
    4: (0.0, -3.2922e-02, 2.8919e-01, -4.4373e-01, -1.0945e+00, 0.0, 0.0, 0.0),
    6: (-51.918, -9.004e-02, 1.1746e-01, -5.0457e+00, 8.2788e-01, -1.4275e+00, -3.7757e+01, -2.1583e+02),
    7: (2.4193, -1.6404e-01, -5.7681e-01, 5.3171e-01, 1.967e-01, 2.4312e+00, -1.138e+01, -1.2574e+01),
    8: (-0.41139, -4.442e-01, -7.6958e-01, 6.5842e-01, 3.1991e+00, 5.2538e-01, -1.2649e+01, 1.8446e+01),
    9: (0.0, -5.1517e-02, 7.8239e-02, -9.6458e-02, 8.4596e-02, 0.0, 0.0, 0.0),
    10: (0.0, 1.1906e-01, -8.0769e-02, 1.2369e-02, 2.3879e-02, 0.0, 0.0, 0.0),
    11: (-2.9988, -2.7288e-01, 1.042e-01, 2.9353e-02, 1.3497e-02, 8.7496e-03, 2.995e-03, -7.1292e-03),
    12: (-8.8491, -1.4107e-01, 3.897e-03, 4.0763e-03, 1.4866e-03, 1.4684e-04, -1.8226e-05, -4.3985e-05),
    13: (-3.7452, -9.8938e-02, 2.736e-02, -5.2012e-03, -2.0446e-04, 4.3114e-05, 1.4262e-05, -2.602e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10641999B2/table-1")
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
