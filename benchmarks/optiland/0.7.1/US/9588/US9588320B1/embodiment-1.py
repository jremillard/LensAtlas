"""US9588320B1/embodiment-1: wide-angle lens, 6 elements, 4.075 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.075 / 1.4
HALF_FIELD = 50.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (-40.99625704, 1.934, (1.515, 56.55)),  # 1
    (4.555209289, 5.923, None),
    (INF, 0.495, None),  # 3: stop
    (5.333427366, 2.486, (1.544, 55.96)),
    (-6.781659971, 0.502, None),  # 5
    (-5.697794287, 0.38, (1.642, 22.46)),
    (-8.883957518, 0.401, None),
    (13.19225664, 1.236, (1.544, 55.96)),
    (21.55681832, 0.025, None),
    (8.987806345, 1.072, (1.515, 56.55)),  # 10
    (-3.158875374, 0.025, None),
    (-29.46491425, 1.031, (1.642, 22.46)),
    (3.593484273, 2.412, None),
    (INF, 0.2, (1.517, 64.13)),
    (INF, 1.42, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (43.10876, 7.054243e-03, -5.233264e-04, 3.07789e-05, -1.26065e-06, 3.319093e-08, -5.0516e-10, 3.38e-12),
    2: (-4.707622, 1.714312e-02, -1.502232e-04, -1.359611e-04, 2.680747e-05, -2.017491e-06, 6.604615e-08, -1.30163e-09),
    4: (2.616025, -8.377541e-03, -1.838068e-03, 1.233332e-03, -2.390895e-03, 1.998555e-03, -9.734019e-04, 2.478373e-04),
    5: (2.445397, -1.789549e-02, -3.65752e-03, -1.131622e-03, 1.390351e-03, -4.152857e-04, 5.487286e-05, -2.919339e-06),
    6: (5.645686, -3.379055e-03, -1.225453e-03, -5.979572e-03, 4.556449e-03, -1.177175e-03, 1.370522e-04, -5.974015e-06),
    7: (-21.17147, -1.370959e-02, 6.2502e-03, -5.854426e-03, 4.049451e-03, -1.314592e-03, 2.143097e-04, -1.399894e-05),
    8: (-5.28722, -2.937377e-02, 2.743532e-03, -2.457574e-03, 1.874319e-03, -6.013661e-04, 8.79248e-05, -4.770527e-06),
    9: (62.0, -1.359965e-01, 6.628518e-02, -2.129167e-02, 4.396344e-03, -5.542899e-04, 3.768879e-05, -1.052467e-06),
    10: (-21.14008, -1.263831e-01, 6.965399e-02, -2.116027e-02, 3.819371e-03, -4.042083e-04, 2.280473e-05, -5.165452e-07),
    11: (-7.699904, -1.927804e-02, 2.478376e-03, 1.438785e-03, -7.013749e-04, 1.253214e-04, -9.943196e-06, 2.898397e-07),
    12: (-61.55476, -2.492467e-02, -1.83536e-03, 3.201343e-03, -8.990757e-04, 1.245343e-04, -8.788363e-06, 2.494302e-07),
    13: (-0.3120467, -3.521844e-02, 5.629654e-03, -5.466925e-04, 2.231154e-05, 5.54899e-07, -9.39692e-08, 2.27836e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9588320B1/embodiment-1")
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
