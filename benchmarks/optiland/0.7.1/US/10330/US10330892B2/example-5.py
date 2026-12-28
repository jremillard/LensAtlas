"""US10330892B2/example-5: miniature camera lens, 8 elements, 9.76 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 9.76 / 1.4
HALF_FIELD = 35.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.085, 1.383, (1.5443, 55.86)),  # 1
    (-22.067, 0.046, None),
    (52.315, 0.976, (1.5348, 55.66)),
    (-45.642, 0.083, None),
    (INF, 0.168, None),  # 5: stop
    (4.997, 0.702, (1.6503, 21.54)),
    (3.241, 1.115, None),
    (33.871, 1.819, (1.5348, 55.66)),
    (-11.326, 0.197, None),
    (20.175, 0.847, (1.5348, 55.66)),  # 10
    (11.042, 0.966, None),
    (-32.105, 1.387, (1.5443, 55.86)),
    (-4.516, 0.03, None),
    (28.241, 1.677, (1.6142, 25.58)),
    (9.216, 1.05, None),  # 15
    (16.578, 0.976, (1.5348, 55.66)),
    (4.241, 0.55, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.619, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -4.135e-04, -5.549e-05, 4.888e-06, -1.265e-07, 0.0, 0.0, 0.0),
    2: (0.0, 5.471e-04, 6.748e-05, -3.587e-06, 2.83e-08, 0.0, 0.0, 0.0),
    3: (0.0, 1.066e-03, 3.489e-05, 3.711e-06, -3.416e-07, 0.0, 0.0, 0.0),
    4: (0.0, -1.202e-04, 1.116e-04, -5.746e-06, -2.968e-08, 0.0, 0.0, 0.0),
    6: (-0.1696, -1.085e-02, 1.028e-03, -8.211e-05, 3.033e-06, -4.838e-08, 0.0, 0.0),
    7: (-0.2347, -1.476e-02, 1.177e-03, -1.192e-04, 5.844e-06, -1.957e-07, 0.0, 0.0),
    8: (0.0, 2.274e-04, -2.336e-04, 2.42e-05, -2.312e-06, 0.0, 0.0, 0.0),
    9: (0.0, -2.481e-03, -9.496e-05, 1.87e-06, -3.985e-07, 0.0, 0.0, 0.0),
    10: (0.0, -6.384e-03, -1.112e-04, 6.306e-06, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, -4.574e-03, -3.509e-05, -4.989e-06, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -8.538e-04, 2.978e-04, -3.947e-05, 1.143e-06, 0.0, 0.0, 0.0),
    13: (-1.537, -3.218e-04, 1.867e-04, -2.354e-05, 9.332e-07, 0.0, 0.0, 0.0),
    14: (0.0, -2.096e-03, 4.652e-05, -4.117e-05, 4.988e-06, -2.694e-07, 5.378e-09, 0.0),
    15: (0.0, -1.428e-03, -3.814e-04, 3.678e-05, -1.893e-06, 5.84e-08, -9.962e-10, 7.125e-12),
    16: (0.0, -1.018e-02, 2.357e-04, 1.539e-05, -8.96e-07, 1.713e-08, -1.163e-10, 0.0),
    17: (-5.064, -6.167e-03, 2.863e-04, -1.01e-05, 2.53e-07, -3.572e-09, 2.053e-11, 0.0),
}  # fmt: skip

ELEMENTS = {4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10330892B2/example-5")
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
