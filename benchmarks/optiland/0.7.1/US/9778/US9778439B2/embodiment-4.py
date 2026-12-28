"""US9778439B2/embodiment-4: miniature camera lens, 3 elements, 1.944 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 2399.6
STOP = 1
EPD = 1.944 / 2.2
HALF_FIELD = 42.963

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.02172, None),  # 1: stop
    (1.411, 0.6456, (1.544, 56.09)),
    (-1.64978, 0.26887, None),
    (-0.36295, 0.19067, (1.642, 22.46)),
    (-0.54441, 0.02, None),  # 5
    (1.37712, 0.79205, (1.544, 56.09)),
    (1.93843, 0.10424, None),
    (INF, 0.17597, (1.517, 64.13)),
    (INF, 0.54389, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.1110676, -2.764018e-01, 1.655587e+00, -2.881177e+01, 1.772338e+02, -2.727327e+02, -3.097501e+03, 1.85978e+04, -3.703737e+04, 1.898894e+04),
    3: (-49.13818, -2.098059e+00, 1.216481e+01, -1.004569e+02, 5.751315e+02, -1.861729e+03, 3.084805e+03, -2.061909e+03, 1.261382e+01, -1.074422e+01),
    4: (-3.233806, -3.59249e+00, 2.454375e+01, -4.383268e+01, -9.158487e+01, 7.369234e+02, -2.249369e+03, 3.934874e+03, -3.517272e+03, 1.076593e+03),
    5: (-2.778199, -1.730798e+00, 1.653273e+01, -7.238981e+01, 3.081984e+02, -9.169796e+02, 1.555735e+03, -1.352941e+03, 5.279047e+02, -1.136961e+02),
    6: (-59.22462, -2.101008e-01, 1.472199e+00, -1.414633e+01, 6.738621e+01, -1.960705e+02, 3.506094e+02, -3.640651e+02, 1.887264e+02, -3.16423e+01),
    7: (-5.226612, -3.899924e-01, 7.525561e-01, -1.273214e+00, 1.386173e+00, -9.53105e-01, 3.83007e-01, -8.048162e-02, 8.211851e-03, -9.796242e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9778439B2/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, HALF_FIELD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
# The half field is the angle of the chief ray. The same ray is traced with the object at
# infinity. A close object point would be placed with the paraxial entrance pupil, and its
# chief ray has another angle.
out["ih"] = chief_ray_height(build(ROWS, EPD, HALF_FIELD))
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
