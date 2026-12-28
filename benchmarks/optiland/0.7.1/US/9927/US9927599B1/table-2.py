"""US9927599B1/table-2: miniature camera lens, 5 elements, 2.646 mm, f/2.205. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.646 / 2.205
HALF_FIELD = 40.36

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.187, None),  # 1: stop
    (0.936, 0.431, (1.5441, 56.04)),
    (5.242, 0.036, None),
    (-14.236, 0.221, (1.651, 21.51)),
    (4.21, 0.188, None),  # 5
    (-26.855, 0.13, (1.689, 31.3)),
    (322.422, 0.3, None),
    (-3.152, 0.494, (1.5441, 56.04)),
    (-0.736, 0.222, None),
    (-2.646, 0.277, (1.5352, 56.12)),  # 10
    (1.056, 0.237, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.36, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.68059, 9.595e-02, 6.4028e-02, 1.7086e-01, -1.1471e+00, -1.8365e-01, 5.9434e+00, -1.8072e+01),
    3: (56.396, -4.8484e-01, 1.3323e+00, -2.0936e+00, -1.0831e+00, -2.0872e+00, -8.9164e-01, 1.0491e+01),
    4: (263.9, -1.357e-01, 1.8681e+00, -3.1829e+00, 1.9779e+00, 2.7895e+00, -2.4271e+01, 5.1592e+01),
    5: (34.109, 1.7511e-01, 1.4017e+00, -2.8223e+00, 1.4573e-01, 1.3082e+01, 6.0896e+01, -1.3805e+02),
    6: (2238.1, -7.1828e-01, -2.3256e-01, 1.9141e+00, -1.7496e+01, 1.5663e+01, 1.7885e+02, -3.4663e+02),
    7: (-99.019, -5.5878e-01, -9.1569e-02, 3.3349e-01, -2.1007e+00, -2.5588e+00, 3.3545e+01, -4.2223e+01),
    8: (2.82, 7.0137e-05, -5.0375e-02, 3.2835e-01, -1.1161e+00, 1.3392e+00, -3.2181e-01, -2.0929e-01),
    9: (-3.4433, -1.6516e-01, 1.3503e-01, 2.5541e-01, -3.5905e-01, 1.2029e-01, 4.3023e-02, -2.9519e-02),
    10: (-26.142, -3.4328e-01, 2.8658e-01, -1.064e-01, 1.8947e-02, -1.17e-04, -3.5026e-04, 2.3196e-06),
    11: (-10.491, -2.1685e-01, 1.5681e-01, -8.5094e-02, 2.3746e-02, -1.5011e-03, -8.8708e-04, 1.6581e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9927599B1/table-2")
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
