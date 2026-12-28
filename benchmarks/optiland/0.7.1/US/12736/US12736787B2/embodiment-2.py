"""US12736787B2/embodiment-2: miniature camera lens, 3 elements, 1.037 mm, f/2.005. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 600.0
STOP = 1
EPD = 1.037 / 2.005
HALF_FIELD = 40.68

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.032, None),  # 1: stop
    (0.75145285, 0.234, (1.544, 55.9604)),
    (-4.84620455, 0.127, None),
    (-0.48632932, 0.272, (1.544, 55.9604)),
    (-0.62939258, 0.025, None),  # 5
    (0.40972703, 0.15, (1.6613, 20.3729)),
    (0.43214745, 0.694, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-10.8824, 1.544355e+00, 1.111396e+02, -8.657218e+03, 2.664285e+05, -2.113056e+06, -9.332098e+07, 2.856171e+09, -3.13885e+10, 1.263957e+11),
    3: (272.2223, -2.916006e+00, 2.126933e+02, -1.572666e+04, 6.880928e+05, -1.922589e+07, 3.426172e+08, -3.736413e+09, 2.256512e+10, -5.722554e+10),
    4: (-14.27661, -1.346509e+01, 1.800939e+02, 4.306189e+02, -1.981507e+05, 7.675816e+06, -1.547818e+08, 1.800148e+09, -1.135845e+10, 3.013419e+10),
    5: (-2.770845, -2.978364e+01, 1.056582e+03, -2.719373e+04, 4.884297e+05, -6.013333e+06, 4.938007e+07, -2.567866e+08, 7.611092e+08, -9.744764e+08),
    6: (-21.2387, -1.669836e+00, -1.104054e+02, 4.648233e+03, -1.069069e+05, 1.498021e+06, -1.30684e+07, 6.903518e+07, -2.018127e+08, 2.499173e+08),
    7: (-3.19669, -7.128461e+00, 5.956791e+01, -3.968012e+02, 1.650206e+03, -2.141208e+03, -2.045229e+04, 1.345699e+05, -3.402561e+05, 3.261618e+05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12736787B2/embodiment-2")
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
