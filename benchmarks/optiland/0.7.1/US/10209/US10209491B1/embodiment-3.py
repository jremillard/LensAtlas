"""US10209491B1/embodiment-3: miniature camera lens, 7 elements, 4.47 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.47 / 2
HALF_FIELD = 38.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.213, None),  # 1: stop
    (2.427, 0.598, (1.7842, 65.05)),
    (5.797, 0.145, None),
    (12.766, 0.362, (1.6355, 65.05)),
    (10.648, 0.381, None),  # 5
    (14.711, 0.33, (1.6541, 23.97)),
    (-33.675, 0.252, None),
    (-10.059, 0.672, (1.5914, 55.93)),
    (18.277, 0.219, None),
    (-2.421, 0.277, (1.6355, 21.99)),  # 10
    (-3.971, 0.039, None),
    (1.92, 1.015, (1.5449, 55.93)),
    (3.803, 0.531, None),
    (3.914, 0.476, (2.1773, 22)),
    (2.313, 0.166, None),  # 15
    (INF, 0.3, (1.5168, 64.17)),
    (INF, 0.1717082, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.17547, -1.528377e-02, 7.152305e-03, -1.8038502e-02, 1.1518942e-02, -6.108467e-03, 1.263419e-03, -1.44851e-04),
    3: (-36.058, -3.9114815e-02, 3.5739643e-02, -3.7679286e-02, 1.6921745e-02, -4.547211e-03, 6.92767e-04, -3.87e-05),
    4: (76.306, -8.8808885e-02, 1.0552656e-01, -7.0921677e-02, 4.2308323e-02, -1.70428e-02, 3.483061e-03, -3.27478e-04),
    5: (22.46, -7.0741215e-02, 8.2352201e-02, -7.4861305e-02, 4.9470532e-02, -2.3971173e-02, 5.864812e-03, -6.20187e-04),
    6: (-1056.2, -5.710426e-02, 4.796221e-03, -8.695609e-03, 4.491925e-03, -1.642201e-03, 2.08212e-04, -3.36e-05),
    7: (-218970.0, -2.9907391e-02, 7.999549e-03, -7.17922e-04, 5.189847e-03, -2.89904e-04, 2.08212e-04, -3.36e-05),
    8: (-3471.6, -3.5131907e-02, -2.246626e-03, -9.595926e-03, 3.690445e-03, -1.30165e-04, 2.08212e-04, -3.36e-05),
    9: (-4850.7, -4.2016336e-02, 4.222956e-03, -1.3202035e-02, 4.586389e-03, 1.326487e-03, -1.046381e-03, 1.63018e-04),
    10: (-1.8681, 1.1752913e-02, 7.282038e-03, -2.3206553e-02, 1.9035768e-02, -6.090633e-03, 6.93048e-04, -9.2e-06),
    11: (0.6105, 1.2566098e-02, -2.641281e-02, 1.9413963e-02, -5.892402e-03, 9.95707e-04, -1.14926e-04, 6.62e-06),
    12: (-8.3343, 3.443581e-02, -3.5080321e-02, 1.3137468e-02, -3.562626e-03, 5.36012e-04, -3.11e-05, -1.91e-08),
    13: (-40.753, 2.736551e-02, -1.4325919e-02, 1.310203e-03, -8.39e-05, 7.59e-06, -9.3e-08, 7.42e-10),
    14: (-1.2054, -1.1993093e-01, 2.5140025e-02, -3.271097e-03, 2.20613e-04, -2.7e-06, -2.96e-07, 1.13e-08),
    15: (-0.92994, -1.0635531e-01, 2.7598397e-02, -5.843771e-03, 8.49845e-04, -7.54e-05, 3.59e-06, -6.95e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10209491B1/embodiment-3")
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
