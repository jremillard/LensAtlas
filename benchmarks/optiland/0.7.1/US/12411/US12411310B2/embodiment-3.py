"""US12411310B2/embodiment-3: wide-angle lens, 8 elements, 3.225 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.225 / 2.29
HALF_FIELD = 50.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -2.651, None),  # 1: stop
    (-16.078, 0.542, (1.5444, 55.82)),
    (8.795, 1.026, None),
    (20.565, 0.105, (1.5844, 28.22)),
    (4.709, 0.149, None),  # 5
    (3.709, 0.393, (1.67, 19.39)),
    (11.956, 0.399, None),
    (7.051, 0.839, (1.5444, 55.82)),
    (-3.737, 0.248, None),
    (-48.808, 0.534, (1.67, 19.39)),  # 10
    (5.858, 0.467, None),
    (-195.438, 0.151, (1.6501, 21.44)),
    (33.322, 0.134, None),
    (19.3, 2.024, (1.5444, 55.82)),
    (-1.474, 0.265, None),  # 15
    (2.594, 0.775, (1.64, 23.54)),
    (1.127, 1.271, None),
    (INF, 0.275, (1.5168, 64.2)),
    (INF, 0.228, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-6.3522, 4.615e-02, -1.2198e-02, 2.7802e-03, -4.8442e-04, 6.0055e-05, -5.1432e-06, 2.8314e-07, -8.6985e-09, 1.1885e-10),
    3: (-0.56062, 5.8391e-02, -9.0126e-03, -8.6214e-04, 1.3157e-03, -3.6905e-04, 2.9665e-05, 1.5567e-07, 3.6715e-08, 8.2876e-09),
    4: (-8.0782, 3.8593e-03, -4.0448e-03, -8.4274e-04, -2.0313e-04, 3.2121e-04, -5.0664e-05, 2.9316e-07, 2.9594e-07, 4.6464e-08),
    5: (-0.0072734, -3.9581e-04, -9.0565e-04, -8.6067e-04, -1.7313e-04, 2.0948e-05, 2.8467e-05, 1.1926e-05, 3.3503e-06, 7.8458e-07),
    6: (-2.5867, -4.2515e-03, -1.0778e-03, 1.1159e-04, -5.1422e-05, -5.8132e-05, -3.0504e-05, -9.7648e-06, -4.3155e-06, -4.9686e-06),
    7: (5.2424, -1.6705e-03, -1.5913e-03, 1.4836e-03, -6.9072e-04, 1.1502e-03, -4.5504e-04, -1.3116e-04, -4.9732e-05, 3.7482e-05),
    8: (7.0023, 6.0446e-03, -9.458e-03, 4.8573e-04, 6.8203e-04, -8.8034e-04, -2.3674e-03, -2.7953e-03, -1.1301e-03, 3.4082e-03),
    9: (5.4138, -5.0595e-02, 5.2567e-02, -7.3784e-02, 7.5735e-02, -5.9099e-02, 2.6711e-02, -6.4455e-03, 6.3245e-04, -1.6264e-04),
    10: (1407.5, -1.2886e-01, 7.6944e-02, -8.081e-02, 6.209e-02, -3.4368e-02, 1.0844e-02, -2.1109e-03, 1.7495e-04, 3.1914e-05),
    11: (-0.56014, -7.0292e-02, 3.6548e-02, -1.7971e-02, 6.7567e-03, -1.919e-03, 3.638e-04, -3.9592e-05, 1.8675e-06, -7.4266e-10),
    12: (7127.8, 1.0555e-03, -9.2075e-06, -1.8601e-05, -9.3365e-06, -1.7253e-06, -9.371e-08, 2.4944e-08, 1.2395e-08, 2.9124e-09),
    13: (-1473.3, -1.8166e-03, -2.1906e-04, -4.9239e-05, -1.6305e-06, 7.382e-07, 2.2762e-07, 3.9937e-08, 5.5795e-09, 2.1506e-10),
    14: (33.42, -1.0587e-02, 3.3402e-04, 6.3327e-04, -2.3107e-04, -1.3901e-05, 1.8444e-05, -3.4339e-06, 2.1514e-07, -9.8398e-10),
    15: (-1.3388, 3.3186e-02, -1.8141e-02, 6.0078e-03, -1.3953e-03, 2.3025e-04, -2.4806e-05, 1.4843e-06, -3.8612e-08, -9.9278e-11),
    16: (-9.3147, -1.0632e-03, -4.3038e-03, 9.5622e-04, -9.2907e-05, 3.4961e-06, 7.1884e-08, -8.9357e-09, 1.8013e-10, -5.0302e-13),
    17: (-3.3287, -7.5519e-03, -3.2272e-04, 1.7826e-04, -2.1879e-05, 1.4181e-06, -5.3961e-08, 1.1285e-09, -1.0053e-11, -1.7644e-14),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12411310B2/embodiment-3")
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
