"""US9411131B2/embodiment-7: miniature camera lens, 6 elements, 3.42 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.42 / 1.7
HALF_FIELD = 35.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.2866, 0.469119, (1.565, 58)),  # 1
    (-5.99538, 0.05, None),
    (INF, 0.0, None),  # 3: stop
    (1.76211, 0.3, (1.583, 30.2)),
    (1.43853, 0.640983, None),  # 5
    (-4.76534, 0.3, (1.607, 26.6)),
    (4.1608, 0.05, None),
    (3.57443, 0.978416, (1.565, 58)),
    (-6.73755, 0.189064, None),
    (-2.10986, 0.78978, (1.565, 58)),  # 10
    (-1.1401, 0.05, None),
    (1.16736, 0.519417, (1.565, 54.5)),
    (0.78985, 0.7, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.756036, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (12.466473, 1.89736e-02, -2.36261e-02, 6.05381e-03, -3.53279e-03, 0.0, 0.0),
    2: (-50.0, 2.07038e-02, -2.14762e-02, 3.51469e-03, 1.39755e-04, 0.0, 0.0),
    4: (-5.0659, -1.08458e-02, 6.86963e-03, -1.95561e-02, 1.64355e-02, 0.0, 0.0),
    5: (-4.806836, -2.96702e-02, -2.15468e-02, -7.60562e-03, 1.6502e-03, 0.0, 0.0),
    6: (8.283914, -7.08836e-02, -2.75883e-02, -2.86113e-02, -7.25414e-03, 0.0, 0.0),
    7: (-33.99858, -2.02957e-02, 6.76633e-04, -8.97272e-04, -6.57999e-05, 0.0, 0.0),
    8: (-20.538144, -1.77104e-02, 5.14043e-03, 3.98472e-03, -1.89812e-03, 5.56875e-04, -6.46369e-05),
    9: (-20.871821, 1.79039e-02, -1.03788e-02, -1.18451e-03, -2.56206e-04, 0.0, 0.0),
    10: (-16.561281, 1.97141e-03, 1.10928e-02, -5.13939e-03, -6.88328e-04, 5.40237e-04, -1.27675e-04),
    11: (-2.333164, -3.34938e-02, 4.34909e-03, -1.06711e-03, 6.17426e-04, 0.0, 0.0),
    12: (-3.517746, -3.66543e-02, 7.59381e-03, 3.73524e-04, -8.93901e-04, 1.88845e-04, -1.19886e-05),
    13: (-3.031012, -4.76207e-02, 1.56733e-02, -3.60832e-03, 1.10151e-04, 4.77665e-05, -4.02102e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9411131B2/embodiment-7")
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
