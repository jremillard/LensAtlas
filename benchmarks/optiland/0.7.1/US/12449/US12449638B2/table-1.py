"""US12449638B2/table-1: miniature camera lens, 6 elements, 6.697 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.697 / 2.05
HALF_FIELD = 24.595

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.778, None),  # 1: stop
    (1.909, 1.243, (1.5444, 55.82)),
    (-8.155, 0.03, None),
    (-23.239, 0.237, (1.6701, 19.39)),
    (5.445, 0.418, None),  # 5
    (-193.947, 0.236, (1.5444, 55.82)),
    (5.43, 0.537, None),
    (18.495, 0.239, (1.5876, 29.04)),
    (12.427, 1.198, None),
    (34.883, 0.514, (1.661, 20.53)),  # 10
    (-35.135, 0.405, None),
    (-4.622, 0.306, (1.5346, 55.69)),
    (53.342, 0.382, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.335, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.31793, 3.3326e-03, 4.3676e-04, -5.4449e-04, 2.7234e-03, -4.322e-03, 3.3599e-03, -1.4392e-03, 3.22e-04, -3.0154e-05),
    3: (-92.1, 5.3639e-02, -8.4518e-02, 1.1637e-01, -1.0689e-01, 5.9942e-02, -1.9067e-02, 2.684e-03, 7.254e-05, -4.5311e-05),
    4: (-37.675, 5.6388e-02, -4.4391e-02, 6.6517e-02, -5.4101e-02, 2.0124e-02, -8.5084e-04, -1.4743e-03, 3.0502e-04, -2.0376e-06),
    5: (16.014, 2.6292e-03, 4.5437e-02, -3.906e-02, 5.2889e-02, -3.2143e-02, -3.629e-02, 6.3963e-02, -3.4038e-02, 6.2824e-03),
    6: (-3283.5, 9.9815e-02, -5.5946e-02, 1.0848e-01, 3.9435e-01, -1.9269e+00, 3.3898e+00, -3.0499e+00, 1.3998e+00, -2.5914e-01),
    7: (18.083, 3.1125e-02, 2.4468e-01, -1.4291e+00, 5.4422e+00, -1.293e+01, 1.8856e+01, -1.6407e+01, 7.8032e+00, -1.558e+00),
    8: (279.56, -1.9441e-01, 1.1157e-01, -1.83e-01, -8.9428e-01, 4.7529e+00, -9.8358e+00, 1.0518e+01, -5.7596e+00, 1.2752e+00),
    9: (-328.16, -1.1967e-01, -6.1821e-03, 3.6257e-02, -6.6927e-02, 1.1215e-01, -1.5594e-01, 1.3416e-01, -6.0707e-02, 1.1364e-02),
    10: (-3918.2, -4.501e-02, 1.4419e-02, -1.5261e-02, 8.3176e-03, -3.2399e-03, 1.1734e-03, -3.041e-04, 4.3087e-05, -2.4583e-06),
    11: (-385.85, -7.6365e-02, 2.8993e-02, -1.8463e-02, 1.2348e-02, -6.349e-03, 2.0178e-03, -3.5454e-04, 3.0948e-05, -1.006e-06),
    12: (-45.457, -2.2564e-01, 1.2068e-01, -9.8913e-03, -1.5676e-02, 7.1946e-03, -1.4e-03, 1.3481e-04, -5.6024e-06, 4.1513e-08),
    13: (238.22, -1.5364e-01, 8.7472e-02, -2.0373e-02, -7.45e-04, 1.4888e-03, -3.5464e-04, 3.9444e-05, -1.9961e-06, 2.9073e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12449638B2/table-1")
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
