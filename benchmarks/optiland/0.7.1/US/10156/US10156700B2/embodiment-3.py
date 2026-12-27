"""US10156700B2/embodiment-3: miniature camera lens, 6 elements, 4.975 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.975 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.123, None),  # 1: stop
    (3.438680241, 0.751, (1.544, 55.96)),
    (11.50726925, 0.0, None),
    (INF, 0.352, None),
    (4.716064825, 0.3, (1.642, 22.46)),  # 5
    (3.215874291, 0.167, None),
    (5.37310874, 0.589, (1.544, 55.96)),
    (37.51330081, 0.341, None),
    (-3.817458875, 0.871, (1.544, 55.96)),
    (-3.4737115, 0.097, None),  # 10
    (-2.860111858, 0.327, (1.642, 22.46)),
    (-2.682306523, 0.09, None),
    (1.908959697, 1.036, (1.544, 55.96)),
    (1.603942117, 0.729, None),
    (INF, 0.463, (1.517, 64.13)),  # 15
    (INF, 1.067, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-2.085628, -1.115946e-02, 3.428221e-02, -4.993327e-02, 3.953635e-02, -1.842931e-02, 4.615094e-03, -4.950838e-04, 5.065e-11, -4.98e-11),
    3: (0.2439356, -1.449035e-02, -1.305123e-02, 1.564011e-02, -1.34845e-02, 5.786514e-03, -1.278005e-03, 1.10765e-04, 0.0, 0.0),
    5: (6.706446, -5.872853e-02, 9.725203e-03, -1.801312e-02, 1.910488e-02, -1.297396e-02, 4.099058e-03, -5.014961e-04, 0.0, 0.0),
    6: (0.2080737, -5.649715e-02, 1.509868e-02, -6.81422e-03, 4.966586e-03, -3.22052e-03, 8.337097e-04, -7.16815e-05, 0.0, 0.0),
    7: (-25.45734, 1.608113e-02, -4.478501e-02, 3.187533e-02, -1.242386e-02, 1.899045e-03, 7.843673e-05, -3.115367e-05, 0.0, 0.0),
    8: (41.83236, 3.227838e-02, -5.302031e-02, 3.503941e-02, -2.084069e-02, 8.046047e-03, -1.62582e-03, 1.32153e-04, 0.0, 0.0),
    9: (-0.2043185, 2.109901e-02, 1.478938e-02, -5.448351e-02, 3.805951e-02, -1.077236e-02, 1.271251e-03, -4.378358e-05, 0.0, 0.0),
    10: (-0.1479008, -2.612404e-01, 2.391956e-01, -1.377034e-01, 5.040766e-02, -1.032729e-02, 1.026347e-03, -3.415701e-05, 0.0, 0.0),
    11: (-0.2815444, -1.258625e-01, 8.887666e-02, -1.040803e-02, -4.768864e-03, 1.274375e-03, -5.094577e-05, -6.242368e-06, 0.0, 0.0),
    12: (-0.1650796, 3.232059e-02, -4.479161e-02, 4.437671e-02, -1.845551e-02, 3.831477e-03, -3.953097e-04, 1.622541e-05, 0.0, 0.0),
    13: (-3.992221, -4.394994e-02, 3.545002e-03, 2.728426e-03, -1.123773e-03, 1.83275e-04, -1.408575e-05, 4.204356e-07, 0.0, 0.0),
    14: (-1.257079, -7.478522e-02, 1.698028e-02, -2.632893e-03, 2.595745e-04, -1.575611e-05, 5.402099e-07, -8.14458e-09, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10156700B2/embodiment-3")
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
