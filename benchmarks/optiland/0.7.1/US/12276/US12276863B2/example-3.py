"""US12276863B2/example-3: wide-angle lens, 3 elements, 0.284 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 10.0
STOP = 6
EPD = 0.284 / 2.88
HALF_FIELD = 54.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.2, (1.5168, 64.2)),  # 1
    (INF, 0.01, (1.51, 57.5)),
    (0.13, 0.18, None),
    (0.205, 0.13, (1.55, 44)),
    (INF, 0.2, (1.5168, 64.2)),  # 5
    (INF, 0.04, None),  # 6: stop
    (0.286, 0.06, (1.53, 56)),
    (INF, 0.2, (1.5168, 64.2)),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 0.02, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-1.16949, 2.17835e+01, 5.8594e+02, 1.97923e+04, -1.54923e+06, 3.88932e+07),
    4: (0.234627, -8.16279e+00, -5.63709e+02, 1.06071e+04, 3.25696e+05, -2.41692e+07),
    7: (-37.6746, 1.01499e+02, -8.41613e+03, 7.54769e+03, 4.76035e+07, -2.17281e+09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12276863B2/example-3")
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
