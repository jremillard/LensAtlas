"""US9335519B2/embodiment-6: wide-angle lens, 6 elements, 3.408 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.408 / 2.4
HALF_FIELD = 45.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.049075, None),  # 1: stop
    (4.36709, 0.565298, (1.54, 59.7)),
    (-6.22459, 0.455123, None),
    (-1.67755, 0.3, (1.64, 23.3)),
    (-3.00113, 0.131099, None),  # 5
    (2.54091, 0.504638, (1.565, 58)),
    (5.49636, 0.30522, None),
    (-10.94147, 1.236575, (1.565, 58)),
    (-0.85934, 0.242288, None),
    (-0.60691, 0.307007, (1.64, 23.3)),  # 10
    (-0.66763, 0.05, None),
    (128.77411, 0.356193, (1.607, 26.6)),
    (1.01884, 0.6, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.452186, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-16.193093, -7.16917e-03, -4.3357e-02, 2.88142e-02, -5.85885e-02, 0.0, 0.0),
    3: (34.187472, -4.37691e-02, -3.56209e-02, -4.59983e-04, -1.76737e-02, 0.0, 0.0),
    4: (0.05653, 4.61719e-02, -8.1205e-02, -3.26101e-03, -8.73214e-03, 0.0, 0.0),
    5: (-0.050808, -6.60264e-03, -2.5433e-02, -9.79142e-04, 3.28157e-04, 0.0, 0.0),
    6: (-8.379665, -7.65116e-03, -4.63733e-03, -1.66102e-03, -1.83018e-04, 0.0, 0.0),
    7: (-4.334319, -1.20958e-02, -5.2056e-03, 1.3153e-04, -2.9557e-04, 0.0, 0.0),
    8: (23.910169, -2.9463e-02, 8.64431e-03, 7.74186e-04, -3.41519e-04, 1.07043e-05, 4.73847e-06),
    9: (-3.794206, -1.58922e-02, -3.23671e-03, 1.01411e-04, 2.10481e-05, -1.13772e-05, 5.44197e-06),
    10: (-2.479933, -7.24485e-03, -3.90547e-04, -1.15133e-03, 1.24894e-04, 0.0, 0.0),
    11: (-2.15484, -4.53366e-03, 1.29055e-03, 3.84941e-05, 1.30298e-04, -1.16815e-05, 2.30432e-06),
    12: (-42.846816, -5.68333e-03, -6.62824e-03, 9.24076e-04, -4.84652e-05, 0.0, 0.0),
    13: (-4.643531, -2.51425e-02, 5.49868e-03, -1.11772e-03, 1.16324e-04, -5.9833e-06, 1.15439e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9335519B2/embodiment-6")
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
