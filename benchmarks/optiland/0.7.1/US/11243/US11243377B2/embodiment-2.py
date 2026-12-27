"""US11243377B2/embodiment-2: miniature camera lens, 5 elements, 3.561 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.561 / 2.03
HALF_FIELD = 38.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.271, None),  # 1: stop
    (1.389, 0.589, (1.5439, 55.95)),
    (8.13, 0.069, None),
    (-33.862, 0.23, (1.6614, 20.41)),
    (5.095, 0.29, None),  # 5
    (4.461, 0.245, (1.6614, 20.41)),
    (4.481, 0.43, None),
    (-9.6, 0.705, (1.5439, 55.95)),
    (-1.534, 0.329, None),
    (2.465, 0.349, (1.5348, 55.69)),  # 10
    (0.867, 0.407, None),
    (INF, 0.3, (1.5168, 64.17)),
    (INF, 0.396, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-2.40108, 8.85574e-02, 2.27518e-01, -1.87981e+00, 8.58634e+00, -2.45154e+01, 4.38153e+01, -4.77821e+01, 2.89833e+01, -7.50386e+00),
    3: (-91.4171, -1.24792e-01, 1.67509e-01, 2.98148e-01, -2.56736e+00, 9.55383e+00, -2.30901e+01, 3.34811e+01, -2.62858e+01, 8.5912e+00),
    4: (456.8, -1.28374e-01, 5.47221e-01, -3.71933e-01, -1.10286e+00, 5.88407e+00, -1.57729e+01, 2.50083e+01, -2.12146e+01, 7.40231e+00),
    5: (-8.29098, -3.23051e-02, 2.94862e-01, 1.01963e+00, -7.78714e+00, 2.72946e+01, -5.89829e+01, 7.93057e+01, -6.00696e+01, 1.96364e+01),
    6: (-61.7086, -2.36855e-01, 2.04774e-01, -1.86084e+00, 8.88411e+00, -2.6728e+01, 4.96246e+01, -5.56738e+01, 3.48015e+01, -9.26334e+00),
    7: (-20.2394, -1.9607e-01, 3.2725e-02, -1.63341e-01, 8.05985e-01, -2.41623e+00, 4.19023e+00, -4.16823e+00, 2.26433e+00, -5.12134e-01),
    8: (40.872, 2.80049e-02, -1.88535e-01, 3.76277e-01, -4.14815e-01, 2.70891e-01, -9.4272e-02, 9.52395e-03, 3.11916e-03, -6.57935e-04),
    9: (-1.57635, -5.85958e-02, 8.32983e-02, -1.04308e-01, 1.03673e-01, -2.02432e-02, -2.66387e-02, 1.75869e-02, -4.13327e-03, 3.51439e-04),
    10: (-52.5328, -5.54069e-01, 4.83742e-01, -2.7418e-01, 1.24903e-01, -4.61543e-02, 1.30508e-02, -2.56844e-03, 3.0415e-04, -1.60084e-05),
    11: (-6.04136, -2.46094e-01, 2.0544e-01, -1.19001e-01, 4.77921e-02, -1.33331e-02, 2.52723e-03, -3.12101e-04, 2.28569e-05, -7.57459e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11243377B2/embodiment-2")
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
