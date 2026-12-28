"""US9645358B2/embodiment-3: miniature camera lens, 6 elements, 4.569 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.569 / 1.8
HALF_FIELD = 40.013

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 1.0, None),  # 1: stop
    (INF, -0.447, None),
    (2.129178719, 0.635, (1.565, 58)),
    (15.77915859, 0.145, None),
    (4.816915274, 0.23, (1.65, 21.4)),  # 5
    (2.500055121, 0.544, None),
    (-71.17282875, 0.604, (1.565, 58)),
    (-3.053572928, 0.135, None),
    (-2.04825357, 0.23, (1.565, 54.5)),
    (-4.018506261, 0.654, None),  # 10
    (6.834638084, 0.758, (1.544, 55.9)),
    (-2.469632806, 0.551, None),
    (-2.873617191, 0.403, (1.543, 56.5)),
    (2.652866815, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),  # 15
    (INF, 0.321, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.1676846, 1.909695e-03, 2.404175e-03, -1.68929e-03, 1.138219e-03, 0.0, 0.0),
    4: (-30.03059, -9.001132e-03, 1.16053e-02, -2.079612e-03, -3.374075e-04, 0.0, 0.0),
    5: (-50.0, -1.946733e-02, 1.897947e-02, -1.361008e-04, -3.1408e-03, 0.0, 0.0),
    6: (-9.286212, 1.446702e-02, 2.190639e-02, -5.394034e-03, 2.175819e-03, 0.0, 0.0),
    7: (42.76897, -3.480237e-02, -9.682224e-03, -1.589135e-03, -1.107965e-05, 0.0, 0.0),
    8: (3.028528, 5.313816e-03, 5.38902e-04, -2.91045e-03, 9.385948e-04, 0.0, 0.0),
    9: (-2.819481, 1.125978e-02, 3.844265e-03, 1.110065e-03, -7.760045e-04, 0.0, 0.0),
    10: (-1.535629, -1.964083e-03, 2.798811e-03, 4.612556e-04, -8.249316e-06, 0.0, 0.0),
    11: (-37.32139, -6.726646e-03, 2.37051e-04, -8.400961e-05, -2.744622e-05, -1.586038e-06, 5.799037e-07),
    12: (-7.329203, 7.049072e-04, 1.961292e-04, -8.302125e-05, -3.002794e-06, 4.065938e-07, 1.487783e-07),
    13: (-0.2081542, -5.953699e-03, 2.174518e-04, 1.848253e-04, 1.482995e-05, 8.081791e-08, -1.563325e-07),
    14: (-16.73806, -1.204394e-02, 9.0759e-04, -7.201617e-05, -2.028955e-06, 9.891049e-08, -4.86052e-09),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9645358B2/embodiment-3")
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
