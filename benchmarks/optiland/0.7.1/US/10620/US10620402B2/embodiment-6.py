"""US10620402B2/embodiment-6: miniature camera lens, 7 elements, 3.678 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.678 / 1.9
HALF_FIELD = 37.995

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.24, None),  # 1: stop
    (2.102, 0.421, (1.713, 53.8)),
    (5.863, 0.032, None),
    (2.681, 0.255, (1.661, 20.4)),
    (2.093, 0.44, None),  # 5
    (-7.341, 0.241, (1.64, 23.5)),
    (-5.882, 0.036, None),
    (-22.267, 0.86, (1.545, 54.6)),
    (-15.904, 0.024, None),
    (-13.994, 0.253, (1.64, 23.5)),  # 10
    (4.707, 0.138, None),
    (1.775, 0.58, (1.713, 53.8)),
    (14.592, 0.91, None),
    (-0.690216289, 0.123, (1.535, 56.1)),
    (-0.843773684, 0.217, None),  # 15
    (INF, 0.11, (1.713, 53.83)),
    (INF, 0.386, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.24127, -7.0391e-03, 1.3202e-01, -5.0804e-01, 1.2661e+00, -1.9569e+00, 1.9198e+00, -1.1417e+00, 3.6508e-01, -4.3485e-02),
    3: (-248.95, -7.2941e-02, 3.3545e-01, -9.3877e-01, 2.4994e+00, -4.938e+00, 6.4627e+00, -5.2732e+00, 2.4463e+00, -4.9217e-01),
    4: (-49.64, -7.7612e-02, 3.7972e-01, -1.6114e+00, 5.7361e+00, -1.385e+01, 2.1334e+01, -2.0179e+01, 1.0679e+01, -2.4166e+00),
    5: (2.1487, -1.4364e-01, 5.1962e-02, -7.58e-02, 2.829e-01, -8.6873e-01, 1.0885e+00, -5.7476e-01, -2.9648e-02, 1.089e-01),
    6: (0.0, -1.3738e-01, -6.3807e-02, 4.2788e-03, 1.0433e-01, -2.928e-01, 2.4155e-01, 3.8964e-02, -1.0243e-01, 4.2205e-02),
    7: (-17.236, -5.6558e-02, -2.4005e-01, 5.1647e-01, -1.4139e+00, 3.2646e+00, -4.772e+00, 4.1487e+00, -1.9024e+00, 3.5036e-01),
    8: (-150.59, 3.839e-02, -9.8078e-02, 4.1522e-02, -4.6001e-03, 1.4672e-02, -6.7456e-03, 0.0, 0.0, 0.0),
    9: (91.176, -1.8505e-01, 3.0019e-02, -8.0949e-03, 1.0009e-02, -4.2424e-03, 9.4174e-04, 0.0, 0.0, 0.0),
    10: (0.0, -1.9368e-01, 6.3509e-02, -3.1064e-04, 3.2291e-03, -1.621e-03, -3.3987e-04, 0.0, 0.0, 0.0),
    11: (-652.46, -1.3311e-01, 8.7392e-02, -7.5301e-02, 8.5097e-02, -5.7381e-02, 1.994e-02, -2.7717e-03, -1.7619e-04, 6.8036e-05),
    12: (-21.16, 1.2829e-01, -3.1882e-01, 4.1403e-01, -3.5525e-01, 1.8351e-01, -5.4523e-02, 8.1336e-03, -4.1443e-04, -5.5621e-07),
    13: (0.0, -1.5735e-02, 5.4354e-03, -1.691e-02, 6.3516e-03, -5.1515e-04, -2.2963e-04, 5.5654e-05, -1.964e-06, -2.1508e-07),
    14: (-3.1557, -2.0212e-01, 1.373e-01, -4.5257e-02, 8.2529e-03, -6.4405e-04, 4.2603e-05, -1.6207e-05, -1.5932e-06, 7.0481e-07),
    15: (-8.2144, -1.4669e-01, 1.5183e-01, -8.1072e-02, 2.6625e-02, -5.5714e-03, 6.9471e-04, -4.3507e-05, 6.564e-07, 2.2598e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10620402B2/embodiment-6")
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
