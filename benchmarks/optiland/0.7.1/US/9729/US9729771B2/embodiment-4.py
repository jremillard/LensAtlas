"""US9729771B2/embodiment-4: miniature camera lens, 3 elements, 2.413 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 600.0
STOP = 3
EPD = 2.413 / 2.2
HALF_FIELD = 36.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.851312071, 0.495164789, (1.535, 56.07)),  # 1
    (2.24, 0.132891037, None),
    (INF, 0.281052598, None),  # 3: stop
    (-1.129309605, 0.334690731, (1.643, 22.47)),
    (-1.84, 0.221643734, None),  # 5
    (1.114126731, 0.505618418, (1.544, 56.09)),
    (1.33, 0.118863173, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.60007552, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.122106, -6.4332e-04, -2.58026e-02, 1.00186e+00, -4.23805e+00, 9.91922e+00, -1.17917e+01, 8.8741e+00),
    2: (14.5448, -9.87186e-02, 2.63247e+00, -5.88099e+01, 5.75648e+02, -3.00096e+03, 7.91934e+03, -8.51578e+03),
    4: (0.853809, -7.81909e-01, -8.49939e-01, 3.03407e+01, -3.11976e+02, 1.45641e+03, -2.89774e+03, 1.35594e+03),
    5: (0.448992, -1.6931e+00, 5.85139e+00, -1.67037e+01, 2.77661e+01, -5.4662e+00, -2.59816e+01, 1.43091e+01),
    6: (-14.4104, -7.9092e-01, 4.9829e-01, 2.9354e-01, -3.15288e-01, -9.6693e-02, 1.67006e-01, -4.43712e-02),
    7: (-3.6109, -5.19895e-01, 4.24519e-01, -3.12444e-01, 1.42703e-01, -2.76209e-02, -3.11872e-03, 1.34499e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9729771B2/embodiment-4")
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
