"""US12411311B2/embodiment-3: wide-angle lens, 7 elements, 6.264 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.264 / 1.6
HALF_FIELD = 51.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (50.0, 1.0, (1.774, 49.6)),  # 1
    (4.456, 2.94, None),
    (-30.0, 1.611, (1.81, 41)),
    (-21.0, 0.6, None),
    (21.146, 2.551, (1.9537, 32.32)),  # 5: stop
    (-10.07, 0.0, None),
    (-10.07, 0.8, (1.5174, 52.19)),
    (11.606, 0.633, None),
    (10.107, 3.974, (1.6921, 54.57)),
    (-6.878, 0.0, None),  # 10
    (-6.878, 0.806, (1.9229, 18.9)),
    (-77.195, 0.205, None),
    (14.278, 3.359, (1.7433, 49.34)),
    (-23.865, 0.403, None),
    (INF, 0.4, (1.5168, 64.21)),  # 15
    (INF, 8.248, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (105.63, -3.6645e-04, -3.2648e-05, 9.9226e-07, 2.0032e-08, -1.397e-09),
    2: (0.057717, 6.9303e-04, -5.4109e-05, -7.7723e-08, 1.2845e-07, 1.3919e-09),
    3: (-83.399, 7.285e-04, -9.8556e-06, 1.2989e-06, 7.2341e-08, 1.9118e-09),
    4: (-14.483, 1.5478e-04, -1.0031e-05, -8.0541e-07, 1.15e-07, -2.0905e-10),
    13: (3.8745, 2.3772e-04, 2.6665e-05, -1.6177e-06, 5.9282e-08, -7.586e-10),
    14: (-11.735, 9.9744e-04, 1.0816e-05, 1.7072e-06, -8.8881e-08, 2.6969e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12411311B2/embodiment-3")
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
