"""US10359606B2/embodiment-4: camera lens, 7 elements, 20.215 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 20.215 / 1.6
HALF_FIELD = 20.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -3.459, None),  # 1: stop
    (7.00386366, 5.601, (1.565, 58)),
    (-24.31110037, 0.05, None),
    (45.90029251, 0.3, (1.661, 20.4)),
    (54.77832667, 0.05, None),  # 5
    (67.70886003, 0.326, (1.661, 20.4)),
    (9.724386101, 1.582, None),
    (15.11627991, 0.805, (1.514, 56.8)),
    (9.465451841, 2.206, None),
    (14.25621175, 0.829, (1.661, 20.4)),  # 10
    (17.86421754, 2.323, None),
    (-16.96849987, 0.881, (1.565, 58)),
    (31.40453832, 0.433, None),
    (16.36028564, 1.758, (1.661, 20.4)),
    (27.80432036, 0.5, None),  # 15
    (INF, 0.2, (1.517, 64.2)),
    (INF, 2.171, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.1809138, -1.329363e-05, -1.163205e-06, 4.497677e-08, -1.693399e-09),
    3: (-30.76996, 2.946445e-04, -1.728447e-06, -5.359113e-08, 1.168999e-09),
    4: (0.20171, -2.377517e-04, 8.870397e-06, 2.97917e-07, -6.795876e-09),
    5: (20.64606, 6.121873e-04, 3.78079e-08, 9.859914e-09, 1.622781e-08),
    6: (49.37361, 5.733525e-04, 1.839468e-05, 6.010309e-08, 1.710851e-08),
    7: (1.962423, -4.993617e-04, 2.605521e-05, 3.333354e-07, 7.234915e-08),
    8: (2.170633, -8.219639e-04, -8.131488e-06, 2.902613e-06, -2.311871e-08),
    9: (-1.474257, -1.785897e-03, 8.379151e-06, 1.552936e-06, -6.36933e-08),
    10: (-15.48409, -1.849951e-03, -6.877626e-05, -6.417975e-06, 1.894795e-07),
    11: (-16.18086, -1.530702e-03, -3.797128e-05, -4.749987e-06, 2.652869e-07),
    12: (11.89178, -2.650959e-03, -1.322045e-05, 2.613703e-07, -8.783248e-08),
    13: (25.61016, -2.564149e-03, -7.910179e-06, 3.184314e-07, -1.781698e-08),
    14: (-5.906104, -1.28298e-03, 2.745492e-05, -4.807726e-07, 3.607162e-09),
    15: (-50.0, -1.472775e-03, 3.140073e-05, -4.457155e-07, 1.496984e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10359606B2/embodiment-4")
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
