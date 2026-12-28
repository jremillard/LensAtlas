"""US12372752B2/example-2: camera lens, 6 elements, 12.61 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 12.61 / 2.88
HALF_FIELD = 32.03

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.823, 1.15, (1.883, 40.8)),  # 1
    (16.892, 2.16, None),
    (INF, 0.52, None),  # 3: stop
    (6.147, 0.91, (2.001, 29.1)),
    (-25.011, 0.1, None),  # 5
    (-14.102, 0.4, (1.92286, 20.9)),
    (5.154, 1.5, None),
    (-45.358, 0.8, (1.6707, 19.3)),
    (-357.393, 0.57, None),
    (-255.281, 1.25, (1.6391, 23.5)),  # 10
    (-11.726, 0.15, None),
    (6.2, 1.9, (1.5439, 56)),
    (6.564, 4.817244, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    8: (0.0, -4.2682e-03, 1.7777e-03, -2.26805e-04, 1.4259e-05, -3.72229e-07, 0.0),
    9: (0.0, -1.10581e-02, 2.37005e-03, -2.13564e-04, 9.92956e-06, -1.98013e-07, 0.0),
    10: (0.0, -2.65169e-03, 3.87732e-04, -3.29307e-05, 1.5118e-06, -2.70444e-08, 0.0),
    11: (0.0, 1.51347e-03, -3.58082e-04, 3.04816e-05, -1.03923e-06, 1.28063e-08, 0.0),
    12: (0.0, -7.34033e-03, 2.53991e-05, 1.97107e-05, -1.02262e-06, 2.13649e-08, -1.76667e-10),
    13: (0.0, -6.88663e-03, 1.95188e-04, -4.24138e-06, 3.40242e-08, 7.1716e-10, -1.74573e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12372752B2/example-2")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
