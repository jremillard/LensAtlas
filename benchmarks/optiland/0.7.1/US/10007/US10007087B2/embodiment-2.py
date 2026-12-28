"""US10007087B2/embodiment-2: miniature camera lens, 3 elements, 2.571 mm, f/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.571 / 1
HALF_FIELD = 42.4978

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.271261931, 5.258, (1.661, 20.4)),  # 1
    (1.203848674, 3.339, None),
    (INF, 0.0, None),  # 3: stop
    (5.905952835, 2.742, (1.565, 58)),
    (-6.074534252, 0.664, None),  # 5
    (2.430010403, 3.131, (1.565, 58)),
    (-2.021197172, 0.45, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 0.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.37291, 4.406133e-06, 1.980339e-05, -3.233368e-07, -2.930434e-09),
    2: (-2.181644, 9.695328e-02, -3.289736e-03, -2.54499e-03, 1.009121e-03),
    4: (3.263455, -7.614278e-03, -9.257035e-03, 5.90094e-03, -1.648841e-03),
    5: (5.704705, -3.447282e-02, 1.055043e-02, -2.075685e-03, 1.63472e-04),
    6: (-6.959657, 1.105146e-02, -4.585929e-03, 8.335412e-04, -9.322311e-05),
    7: (-6.843423, 5.766379e-03, -1.369451e-03, -3.540751e-05, 4.816265e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10007087B2/embodiment-2")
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
