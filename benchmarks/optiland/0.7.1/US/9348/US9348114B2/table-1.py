"""US9348114B2/table-1: miniature camera lens, 6 elements, 4.544 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.544 / 1.8
HALF_FIELD = 40.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.073622, None),  # 1: stop
    (5.91674, 1.007578, (1.565, 58)),
    (-7.82517, 0.671487, None),
    (-11.5883, 0.3, (1.632, 23.4)),
    (6.82782, 0.380768, None),  # 5
    (7.60422, 1.085297, (1.565, 58)),
    (-21.0033, 0.074713, None),
    (-11.0301, 0.401899, (1.514, 56.8)),
    (4.4367, 0.094268, None),
    (5.22118, 1.725967, (1.565, 58)),  # 10
    (-1.5565, 0.05, None),
    (1.85705, 0.663022, (1.607, 26.6)),
    (0.8556, 1.2, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.383172, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-46.05437, 1.87828e-02, -1.61099e-02, 5.29218e-03, -1.40097e-03, 0.0, 0.0),
    3: (15.880578, -9.06586e-03, -3.37286e-03, 3.56959e-04, -1.78773e-04, 0.0, 0.0),
    4: (7.334064, -1.98221e-02, -2.86871e-04, -9.74789e-04, 3.04607e-04, 0.0, 0.0),
    5: (-23.074652, -5.78739e-03, -2.43146e-04, -4.91302e-05, 2.76644e-05, 0.0, 0.0),
    6: (0.817823, -1.17549e-02, -1.18407e-03, 1.1426e-04, -8.13096e-05, 0.0, 0.0),
    7: (50.0, -1.13369e-02, -1.36233e-03, -5.0542e-05, 6.44586e-07, 0.0, 0.0),
    8: (10.974182, -9.75661e-03, 1.0508e-04, 1.06265e-04, -2.14377e-06, 0.0, 0.0),
    9: (-33.419352, -1.07781e-02, -3.02778e-04, -1.32779e-04, 6.20348e-06, 0.0, 0.0),
    10: (-31.200286, -9.42065e-03, 3.55678e-04, -4.76291e-05, -2.36227e-05, 5.35181e-06, -2.51994e-07),
    11: (-3.186587, -1.01283e-02, 6.6102e-04, 1.57823e-04, 6.62146e-06, -4.33639e-06, 2.90248e-07),
    12: (-7.322823, -1.40442e-02, 9.45486e-04, 2.46147e-05, -3.1645e-05, 4.04202e-06, -1.52938e-07),
    13: (-2.908476, -1.27556e-02, 1.34209e-03, -7.79973e-05, -1.03157e-06, 2.95485e-07, -9.64765e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9348114B2/table-1")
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
