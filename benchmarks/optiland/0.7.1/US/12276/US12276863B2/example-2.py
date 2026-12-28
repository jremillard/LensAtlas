"""US12276863B2/example-2: wide-angle lens, 3 elements, 0.235 mm, f/2.88. Optiland 0.7.1.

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
EPD = 0.235 / 2.88
HALF_FIELD = 59.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.1, (1.5168, 64.2)),  # 1
    (INF, 0.01, (1.51, 57.5)),
    (0.118, 0.14, None),
    (0.16, 0.1, (1.56318, 39.6)),
    (INF, 0.1, (1.5168, 64.2)),  # 5
    (INF, 0.09, None),  # 6: stop
    (0.232, 0.06, (1.51, 57.5)),
    (INF, 0.1, (1.5168, 64.2)),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.02, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.811341, -1.78031e+01, 1.00708e+03, 3.94833e+03, -2.8587e+06, 5.07388e+07),
    4: (-5.24295, 1.20898e+02, -4.98544e+03, 1.15921e+05, -3.0041e+06, 3.92272e+07),
    7: (-18.056, 4.34353e+01, -1.72697e+03, -5.87235e+04, 7.12574e+06, -1.59311e+08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12276863B2/example-2")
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
