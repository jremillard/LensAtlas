"""US10209491B1/embodiment-2: miniature camera lens, 7 elements, 4.358 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.358 / 2
HALF_FIELD = 38.77

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.167, None),  # 1: stop
    (2.884, 0.447, (2.0963, 63.89)),
    (4.645, 0.133, None),
    (10.208, 0.503, (1.6355, 24.61)),
    (5.578, 0.299, None),  # 5
    (5.162, 0.359, (1.6541, 23.97)),
    (-67.104, 0.288, None),
    (-40.366, 0.659, (1.5449, 55.93)),
    (-24.759, 0.228, None),
    (-2.136, 0.299, (1.6355, 21.91)),  # 10
    (-4.057, 0.117, None),
    (2.241, 1.058, (1.5449, 55.93)),
    (5.584, 0.546, None),
    (5.588, 0.317, (1.993, 22)),
    (2.434, 0.22, None),  # 15
    (INF, 0.3, (1.5168, 64.17)),
    (INF, 0.125, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.045009, -1.3300406e-02, 8.455694e-03, -1.8362395e-02, 1.1634482e-02, -5.81983e-03, 1.263419e-03, -1.44851e-04),
    3: (-15.127, -3.5234275e-02, 3.6079094e-02, -3.8095333e-02, 1.6133015e-02, -4.776541e-03, 6.92767e-04, -3.87e-05),
    4: (-14.363, -9.5216383e-02, 9.9564451e-02, -7.2251697e-02, 4.1829325e-02, -1.7219432e-02, 3.483061e-03, -3.27478e-04),
    5: (-2.7511, -8.7496154e-02, 8.6495696e-02, -7.4901076e-02, 4.9079314e-02, -2.3665651e-02, 5.864812e-03, -6.20187e-04),
    6: (-35.274, -4.0043707e-02, 4.438992e-03, -1.0666241e-02, 4.950642e-03, -7.5352e-04, 2.08212e-04, -3.36e-05),
    7: (-2593100.0, -3.5486181e-02, 6.445328e-03, -2.904831e-03, 4.581059e-03, -3.39551e-04, 2.08212e-04, -3.36e-05),
    8: (-64986.0, -2.6822554e-02, 1.020678e-03, -5.266807e-03, 5.01406e-03, -1.384322e-03, 2.08212e-04, -3.36e-05),
    9: (95.008, -3.9775844e-02, 4.825013e-03, -1.3078806e-02, 4.585703e-03, 1.366666e-03, -1.046381e-03, 1.63018e-04),
    10: (-1.7533, 8.332017e-03, 5.831639e-03, -2.3187061e-02, 1.9188865e-02, -6.048644e-03, 6.93048e-04, -9.2e-06),
    11: (-0.29964, 1.4789228e-02, -2.5458148e-02, 1.9490653e-02, -5.893206e-03, 1.006619e-03, -1.14926e-04, 6.62e-06),
    12: (-9.4199, 3.3459806e-02, -3.4784943e-02, 1.3181973e-02, -3.558828e-03, 5.36389e-04, -3.11e-05, -1.91e-08),
    13: (-170.02, 2.9630631e-02, -1.4869564e-02, 1.213082e-03, -8.66e-05, 1.02e-05, -9.3e-08, 7.42e-10),
    14: (-0.84455, -1.1943036e-01, 2.5117327e-02, -3.275716e-03, 2.16776e-04, -4.29e-06, -2.96e-07, 1.13e-08),
    15: (-0.84479, -1.0377159e-01, 2.7659974e-02, -5.857988e-03, 8.48222e-04, -7.54e-05, 3.59e-06, -6.95e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10209491B1/embodiment-2")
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
