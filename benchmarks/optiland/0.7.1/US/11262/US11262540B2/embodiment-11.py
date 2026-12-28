"""US11262540B2/embodiment-11: miniature camera lens, 8 elements, 6.05 mm, f/1.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.05 / 1.56
HALF_FIELD = 19.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.041, 1.3, (1.545, 56)),  # 1
    (-9.39, -0.092, None),
    (INF, 0.137, None),  # 3: stop
    (-9.933, 0.17, (1.669, 19.5)),
    (10.087, 0.235, None),  # 5
    (7.81, 0.244, (1.543, 56.5)),
    (-20.922, 0.255, None),
    (INF, 0.0, None),
    (-23.137, 0.253, (1.53, 55.8)),
    (3.682, 0.611, None),  # 10
    (5.154, 0.18, (1.584, 28.2)),
    (-6.749, 0.069, None),
    (-13.738, 0.18, (1.634, 23.8)),
    (3.575, 0.774, None),
    (-355.132, 0.17, (1.534, 55.9)),  # 15
    (2.546, 0.067, None),
    (11.545, 0.553, (1.65, 21.5)),
    (-20.482, 0.3, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.26, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.63939, 3.4326e-03, 3.6745e-03, -4.2343e-03, 2.4145e-03, -8.0969e-04, 9.6298e-05, 0.0),
    2: (21.045, -8.2005e-03, 3.8905e-02, -3.308e-02, 1.3681e-02, -2.8282e-03, 2.4269e-04, 0.0),
    4: (-90.0, -2.3078e-02, 9.3193e-02, -7.0499e-02, 2.8016e-02, -5.9948e-03, 5.772e-04, 0.0),
    5: (41.077, -2.3231e-02, 1.035e-01, -9.2155e-02, 5.875e-02, -2.3192e-02, 3.7325e-03, 0.0),
    6: (26.345, 9.9879e-03, 2.0998e-02, -2.1418e-02, -8.6583e-03, 2.2703e-02, -7.7143e-03, 0.0),
    7: (-22.143, 1.0848e-01, -6.4375e-02, 5.7529e-02, -8.8155e-02, 7.6999e-02, -2.1184e-02, 0.0),
    9: (-90.0, 5.279e-02, 3.0264e-03, -3.3395e-02, 3.1214e-02, -7.3635e-03, 0.0, 0.0),
    10: (-15.896, -5.2213e-02, 3.7691e-02, -3.4861e-02, 5.3918e-03, 1.3839e-03, 0.0, 0.0),
    11: (-25.589, -1.1178e-01, -1.8788e-01, 5.7656e-02, 5.6074e-03, 2.8218e-02, -1.4163e-02, 0.0),
    12: (7.5808, 1.4353e-01, -2.5331e-01, -8.3746e-02, 3.7276e-01, -2.5003e-01, 5.8622e-02, 0.0),
    13: (76.794, 4.1053e-02, -4.4534e-02, -1.4308e-01, 2.4471e-01, -1.6218e-01, 4.0037e-02, 0.0),
    14: (-82.8, -1.4414e-02, -1.6864e-01, 2.0387e-01, -1.3827e-01, 4.9055e-02, -6.5344e-03, 0.0),
    15: (-90.0, -5.0275e-01, 2.6023e-01, 9.1309e-02, -3.447e-01, 3.474e-01, -1.7004e-01, 3.2302e-02),
    16: (1.1562, -4.2419e-01, 3.0687e-01, -2.3324e-01, 1.4395e-01, -5.5715e-02, 1.0895e-02, -8.1838e-04),
    17: (25.391, -1.8509e-02, 1.2189e-02, -2.6423e-02, 1.8001e-02, -5.5858e-03, 8.7325e-04, -5.6634e-05),
    18: (-82.36, -1.4277e-01, 1.6314e-01, -1.0759e-01, 3.8397e-02, -7.5337e-03, 8.311e-04, -4.4225e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11262540B2/embodiment-11")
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
