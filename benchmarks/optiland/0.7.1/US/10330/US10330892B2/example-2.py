"""US10330892B2/example-2: miniature camera lens, 8 elements, 7.75 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.75 / 1.6
HALF_FIELD = 33.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.183, 1.15, (1.5443, 55.86)),  # 1
    (-25.354, 0.0, None),
    (INF, 0.03, None),  # 3: stop
    (3.355, 0.3, (1.6503, 21.54)),
    (2.365, 0.711, None),  # 5
    (-26.314, 0.682, (1.5348, 55.66)),
    (-7.335, 0.05, None),
    (6.662, 0.525, (1.5348, 55.66)),
    (5.296, 0.458, None),
    (253.193, 0.539, (1.5348, 55.66)),  # 10
    (-111.646, 0.483, None),
    (-7.804, 0.6, (1.5443, 55.86)),
    (-3.067, 0.1, None),
    (-10.03, 1.378, (1.6503, 21.54)),
    (-16.894, 0.506, None),  # 15
    (23.658, 0.6, (1.5348, 55.66)),
    (2.901, 0.34, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.99, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 8.793e-04, -1.165e-03, 2.353e-04, -2.895e-05, 0.0, 0.0, 0.0),
    2: (0.0, 2.599e-03, 1.321e-04, -1.247e-04, 3.136e-06, 0.0, 0.0, 0.0),
    4: (0.0, -4.097e-02, 1.088e-02, -2.047e-03, 1.494e-04, 0.0, 0.0, 0.0),
    5: (0.0, -5.283e-02, 1.271e-02, -3.129e-03, 4.074e-04, -3.393e-05, 0.0, 0.0),
    6: (0.0, 7.952e-03, -1.637e-03, 6.994e-04, -8.636e-05, 0.0, 0.0, 0.0),
    7: (0.0, -1.583e-03, 3.089e-04, 2.398e-05, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -2.056e-02, -9.921e-04, 1.162e-04, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -1.496e-02, -1.479e-03, -6.081e-05, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -1.407e-02, 2.758e-03, -8.92e-04, 7.522e-05, 0.0, 0.0, 0.0),
    11: (0.0, -1.929e-02, -3.824e-04, 1.511e-04, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -1.121e-02, -6.418e-04, -2.679e-05, 0.0, 0.0, 0.0, 0.0),
    13: (-1.747, 2.214e-03, 1.127e-03, -6.564e-04, 6.646e-05, 0.0, 0.0, 0.0),
    14: (0.0, 5.277e-03, 4.946e-04, -1.233e-03, 2.977e-04, -3.55e-05, 1.58e-06, 0.0),
    15: (0.0, 1.003e-02, -4.494e-03, 9.01e-04, -1.145e-04, 8.797e-06, -3.79e-07, 7.107e-09),
    16: (0.0, -3.113e-02, 1.036e-03, 3.938e-04, -5.178e-05, 2.672e-06, -5.858e-08, 3.59e-10),
    17: (-6.553, -2.25e-02, 2.651e-03, -2.41e-04, 1.448e-05, -4.749e-07, 6.35e-09, 0.0),
}  # fmt: skip

ELEMENTS = {4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10330892B2/example-2")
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
