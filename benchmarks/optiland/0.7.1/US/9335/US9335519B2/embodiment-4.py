"""US9335519B2/embodiment-4: miniature camera lens, 6 elements, 3.413 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.413 / 2.4
HALF_FIELD = 35.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.06766, None),  # 1: stop
    (3.04878, 0.487318, (1.565, 58)),
    (-7.09009, 0.709991, None),
    (-1.43163, 0.3, (1.64, 23.3)),
    (-3.32912, 0.200897, None),  # 5
    (8.38244, 0.67283, (1.565, 58)),
    (-2.61902, 0.056493, None),
    (11.54583, 0.3, (1.607, 26.6)),
    (9.60829, 0.248238, None),
    (-10.4681, 0.493445, (1.565, 58)),  # 10
    (-0.9722, 0.05, None),
    (3.17256, 0.3, (1.543, 56.5)),
    (0.60603, 0.8, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.250324, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.55465, -2.04744e-02, -5.346e-02, 4.02998e-02, -9.01545e-02, 0.0, 0.0),
    3: (50.0, -4.06834e-02, -4.42694e-02, 1.90593e-02, -4.06761e-02, 0.0, 0.0),
    4: (-0.068329, 1.62586e-02, -3.97672e-02, 7.47414e-03, -7.98339e-03, 0.0, 0.0),
    5: (2.812943, -1.11566e-02, -1.4304e-02, -3.64371e-03, -2.84756e-04, 0.0, 0.0),
    6: (-35.928756, -1.27474e-02, 2.68891e-04, -2.21446e-04, -5.21893e-04, 0.0, 0.0),
    7: (0.05331, 1.25566e-02, 2.02323e-03, 7.52816e-04, 1.10139e-04, 0.0, 0.0),
    8: (29.119805, -8.2854e-03, -6.60797e-04, -1.19166e-03, -1.5247e-04, 0.0, 0.0),
    9: (12.574354, -2.85222e-03, -2.54574e-03, 5.23081e-04, 2.09055e-04, -4.72916e-05, -6.20378e-06),
    10: (-40.782353, 1.67498e-02, 2.27977e-03, -1.11486e-04, 1.9818e-05, 0.0, 0.0),
    11: (-9.486269, 2.5294e-02, 5.37769e-03, 8.29631e-05, -1.66151e-04, -2.4494e-05, -1.90298e-06),
    12: (-34.69517, -6.47119e-02, 4.31205e-03, 1.5492e-05, 2.69482e-04, 5.12503e-07, -1.55201e-05),
    13: (-4.526706, -4.80206e-02, 7.52866e-03, -8.72562e-04, -6.75179e-05, 1.8416e-06, 1.85082e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9335519B2/embodiment-4")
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
