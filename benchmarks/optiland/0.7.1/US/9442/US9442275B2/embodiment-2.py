"""US9442275B2/embodiment-2: miniature camera lens, 6 elements, 4.572 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.572 / 1.6
HALF_FIELD = 40.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.08107, None),  # 1: stop
    (3.49938, 0.444378, (1.565, 58)),
    (4.75712, 0.167707, None),
    (2.62366, 0.382492, (1.565, 58)),
    (4.38977, 0.744853, None),  # 5
    (-2.56449, 0.2, (1.65, 21.4)),
    (-7.15818, 0.108759, None),
    (5.47393, 2.036524, (1.565, 58)),
    (-5.48949, 0.552125, None),
    (4.90133, 0.6, (1.565, 58)),  # 10
    (-2.2449, 0.386979, None),
    (-6.44523, 0.328736, (1.565, 54.5)),
    (1.58495, 0.8, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.382555, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-9.113506, 2.48482e-02, 1.78583e-03, -2.12172e-03, 9.8885e-04, 0.0, 0.0),
    3: (-47.615752, -1.35223e-02, 1.01746e-02, -4.10422e-03, 1.29268e-03, 0.0, 0.0),
    4: (-10.080163, -2.71561e-02, -1.05799e-02, 1.70679e-03, 1.05359e-04, 0.0, 0.0),
    5: (-1.779355, -4.09948e-02, -1.42668e-02, 3.13075e-03, -1.8998e-04, 0.0, 0.0),
    6: (1.374078, 2.91825e-02, -1.141e-02, 3.95588e-04, 6.91389e-04, 0.0, 0.0),
    7: (4.19442, 4.10708e-03, 8.47317e-04, -3.69577e-04, -8.1186e-05, 0.0, 0.0),
    8: (-48.781708, -1.59373e-03, -8.58368e-04, 1.14046e-04, -6.0951e-05, 0.0, 0.0),
    9: (2.437829, -2.39937e-02, 1.51221e-03, 2.33463e-04, -4.26985e-05, 0.0, 0.0),
    10: (-4.851063, -2.03035e-02, -1.1807e-03, 7.9282e-05, 4.69609e-06, -1.5214e-06, -1.92662e-07),
    11: (-9.407283, 4.67311e-03, -4.89093e-04, -5.23374e-05, -3.6365e-06, 1.19431e-07, 9.81245e-08),
    12: (0.267119, 8.91534e-04, 4.43036e-04, -4.88599e-06, -1.03781e-06, -2.60696e-09, -5.74474e-09),
    13: (-5.024131, -7.74943e-03, 3.20348e-04, 5.86142e-06, -1.87555e-06, -2.20388e-08, 2.00387e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9442275B2/embodiment-2")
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
