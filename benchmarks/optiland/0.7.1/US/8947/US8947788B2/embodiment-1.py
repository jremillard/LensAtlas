"""US8947788B2/embodiment-1: miniature camera lens, 7 elements, 4.1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.1 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.7902, 0.25, (1.64, 23.3)),  # 1
    (3.0266, 0.263, None),
    (INF, -0.164, None),  # 3: stop
    (2.25353, 0.518, (1.544, 55.9)),
    (19.5059, 0.252, None),  # 5
    (3.6125, 0.347, (1.64, 23.3)),
    (2.42275, 0.324, None),
    (12.7567, 0.687, (1.544, 55.9)),
    (-3.157, 0.239, None),
    (-1.1935, 0.325, (1.64, 23.3)),  # 10
    (-1.96146, 0.04, None),
    (-29.2398, 0.904, (1.544, 55.9)),
    (-1.38373, 0.12, None),
    (5.7263, 0.787, (1.544, 55.9)),
    (1.10693, 0.8, None),  # 15
    (INF, 0.2, (1.516, 64.1)),
    (INF, 0.391, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-9.79391, -9.62346e-03, 1.17735e-03, -3.13554e-03, 1.22476e-03, 4.03615e-04, 0.0),
    2: (-13.8249, -2.47259e-02, 1.11101e-02, -7.61782e-03, 4.48759e-03, 1.39428e-03, 0.0),
    4: (-5.08567, -1.32963e-02, 5.66935e-02, -7.01354e-02, 3.75293e-02, 7.4385e-03, -8.65285e-03),
    5: (-1.0, -4.51199e-02, 1.16181e-02, 8.75234e-03, -2.76377e-02, 1.62663e-02, -3.05263e-03),
    6: (-11.9248, -1.09132e-01, 7.18362e-02, -8.03921e-02, 4.48995e-02, -9.55288e-03, -4.3452e-03),
    7: (-2.90099, -8.79236e-02, 4.98763e-02, -2.61518e-02, 9.31836e-03, -4.22028e-03, 3.14527e-04),
    8: (-1.0, -3.03992e-02, -1.21714e-02, 9.61434e-03, -3.67113e-03, -1.42105e-03, 6.83756e-04),
    9: (-4.89645, -1.36966e-02, -2.73105e-02, 5.51112e-03, 5.25437e-04, 2.2936e-04, -4.59259e-06),
    10: (-1.57567, 1.30143e-01, -1.44369e-01, 9.38999e-02, -3.72021e-02, 1.16608e-02, -1.96321e-03),
    11: (-1.41741, 4.18466e-02, -4.44469e-02, 2.77053e-02, -9.83514e-03, 2.53503e-03, -3.0395e-04),
    12: (-1.0, -4.92718e-02, 2.66614e-02, -6.87108e-03, 7.77709e-04, -6.17588e-06, -5.34594e-06),
    13: (-4.6222, -6.97143e-03, -2.64015e-03, 8.80797e-03, -3.34439e-03, 5.23018e-04, -3.07705e-05),
    14: (-4.85293, -5.14983e-02, 7.02809e-03, -4.86238e-04, 2.53995e-05, 3.74772e-06, -4.98328e-07),
    15: (-4.73581, -2.34065e-02, 3.81829e-03, -5.08531e-04, 4.10183e-05, -2.66767e-06, 9.29312e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8947788B2/embodiment-1")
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
