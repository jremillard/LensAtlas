"""US12228705B2/embodiment-1: wide-angle lens, 5 elements, 1.948 mm, f/1.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # the stop is -0.017 in front of it, no result depends on that
EPD = 1.948 / 1.99
HALF_FIELD = 50.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.197, 0.447, (1.544, 56.114)),  # 1: stop
    (-4.927, 0.08, None),
    (-7.864, 0.2, (1.66, 20.37)),
    (7.386, 0.083, None),
    (2.267, 0.226, (1.544, 56.114)),  # 5
    (1.956, 0.184, None),
    (-4.531, 0.631, (1.544, 56.114)),
    (-0.624, 0.08, None),
    (1.262, 0.29, (1.534, 55.77)),
    (0.52, 0.528, None),  # 10
    (INF, 0.21, (1.517, 64.167)),
    (INF, 0.259, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-4.0019, -1.0755e-01, 9.8952e-01, -1.613e+01, 1.3306e+02, -7.2235e+02, 2.7047e+03, -7.1488e+03, 1.1871e+04, -8.8572e+03),
    2: (53.187, -4.3098e-02, -3.1054e+00, 3.0318e+01, -2.3501e+02, 1.1585e+03, -3.4629e+03, 6.1774e+03, -6.0871e+03, 2.5567e+03),
    3: (92.12, 3.6573e-01, -4.4967e+00, 3.0443e+01, -1.6552e+02, 5.4609e+02, -9.4465e+02, 5.9705e+02, 3.621e+02, -4.935e+02),
    4: (-72.163, 3.582e-01, -2.4448e+00, 1.479e+01, -6.2432e+01, 1.564e+02, -2.2057e+02, 1.4388e+02, -5.2597e+00, -2.5598e+01),
    5: (-17.504, -3.8854e-01, 1.474e+00, -1.6931e+01, 1.0949e+02, -4.0712e+02, 9.3018e+02, -1.3018e+03, 1.0232e+03, -3.4334e+02),
    6: (-6.1018, -7.6497e-01, 5.2712e+00, -3.1073e+01, 1.1841e+02, -3.0049e+02, 5.0492e+02, -5.4048e+02, 3.3216e+02, -8.8176e+01),
    7: (-96.269, -5.3629e-01, 2.755e+00, -5.0066e+00, -2.3779e+00, 2.8393e+01, -5.7739e+01, 5.7536e+01, -2.8872e+01, 5.8064e+00),
    8: (-1.599, 1.1523e-01, 4.1741e-02, -9.5469e-01, 2.5774e+00, -3.4737e+00, 3.0819e+00, -1.7517e+00, 5.4813e-01, -7.0079e-02),
    9: (-26.401, 2.6785e-01, -6.7815e-01, 6.3326e-01, -3.6642e-01, 1.4436e-01, -3.7748e-02, 6.1356e-03, -5.5437e-04, 2.1135e-05),
    10: (-3.6601, -2.9663e-02, -9.2031e-02, 8.828e-02, -4.139e-02, 1.1106e-02, -1.7863e-03, 1.7068e-04, -8.9387e-06, 1.9757e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12228705B2/embodiment-1")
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
