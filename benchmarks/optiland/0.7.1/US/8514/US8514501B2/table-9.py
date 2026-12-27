"""US8514501B2/table-9: miniature camera lens, 5 elements, 3.22 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.22 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.143, None),  # 1: stop
    (1.31125, 0.492, (1.535, 56.3)),
    (-9.6851, 0.12, None),
    (-2.74442, 0.25, (1.634, 23.8)),
    (-18.5587, 0.249, None),  # 5
    (-38.6435, 0.25, (1.634, 23.8)),
    (7.3795, 0.231, None),
    (-3.696, 0.794, (1.544, 55.9)),
    (-0.6983, 0.197, None),
    (-7.2547, 0.275, (1.535, 56.3)),  # 10
    (0.84075, 0.6, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.374, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-9.11618, 4.85865e-01, -8.88249e-01, 1.29047e+00, -7.86516e-01, -1.09451e+00, 1.89615e-01, 0.0),
    3: (1.0, -4.46471e-03, -1.80016e-01, -2.04799e-01, 9.62485e-02, -1.78134e+00, 1.41639e+00, 0.0),
    4: (-14.7997, 8.77605e-02, -2.88835e-01, 7.07062e-01, -3.41754e+00, 5.78208e+00, -4.51671e+00, 0.0),
    5: (-20.0, 3.34938e-02, -1.89409e-01, 3.78265e-01, -1.94826e+00, 3.11793e+00, -2.86152e+00, 0.0),
    6: (-20.0, -6.93061e-01, 4.94929e-01, -2.34458e+00, 3.96454e+00, -2.6528e+00, 0.0, 0.0),
    7: (-1.0, -5.50908e-01, 1.09741e+00, -3.45513e+00, 7.76097e+00, -9.78982e+00, 6.8329e+00, -1.94473e+00),
    8: (-9.41016, -1.7031e-01, 4.67436e-01, -1.06054e+00, 1.44136e+00, -9.85182e-01, 2.37541e-01, 0.0),
    9: (-3.6769, -3.27603e-01, 4.2894e-01, -4.79851e-01, 3.30467e-01, -9.07311e-02, 0.0, 0.0),
    10: (0.0, -2.64346e-01, 1.18428e-01, -1.78698e-02, -3.07968e-02, 2.57299e-02, -5.31402e-03, 0.0),
    11: (-7.08589, -2.258e-01, 1.55789e-01, -8.75765e-02, 3.04151e-02, -5.97045e-03, 5.15343e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8514501B2/table-9")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
