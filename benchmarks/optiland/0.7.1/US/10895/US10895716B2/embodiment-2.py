"""US10895716B2/embodiment-2: miniature camera lens, 6 elements, 5.54 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.54 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.655, None),  # 1: stop
    (1.952, 0.923, (1.536, 56.1)),
    (7.269, 0.157, None),
    (9.064, 0.31, (1.641, 19.4)),
    (4.227, 0.28, None),  # 5
    (INF, 0.131, None),
    (14.216, 0.405, (1.564, 30.2)),
    (11.043, 0.328, None),
    (7.381, 0.371, (1.641, 19.4)),
    (8.45, 0.477, None),  # 10
    (24.401, 0.7, (1.567, 28.2)),
    (-2.107, 0.285, None),
    (-4.945, 0.521, (1.564, 30.2)),
    (2.165, 0.6, None),
    (INF, 0.21, (1.508, 64.2)),  # 15
    (INF, 0.56, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.14694, 1.069e-03, 4.3558e-05, 3.1689e-03, -4.3904e-03, 2.368e-03, -5.4343e-04, 0.0, 0.0, 0.0),
    3: (14.726, -4.1586e-02, 2.1823e-02, -1.1234e-02, 3.0877e-03, -5.785e-04, 0.0, 0.0, 0.0, 0.0),
    4: (34.234, -6.8438e-02, 6.7716e-02, -3.4531e-02, 1.3328e-02, -3.6437e-03, 6.9508e-04, 0.0, 0.0, 0.0),
    5: (9.7054, -5.1603e-02, 5.7618e-02, -2.4785e-02, 4.8037e-03, 2.2115e-04, 0.0, 0.0, 0.0, 0.0),
    7: (-99.0, -7.1005e-02, 2.9962e-02, -4.0141e-02, 2.4132e-02, -9.662e-03, 8.4014e-04, 0.0, 0.0, 0.0),
    8: (42.068, -8.8899e-02, 3.5176e-02, -2.3224e-02, -4.8859e-03, 1.3039e-02, -7.4504e-03, 1.4739e-03, 0.0, 0.0),
    9: (6.7381, -1.1302e-01, 5.784e-02, -4.5972e-02, 3.1491e-02, -1.3851e-02, 3.1521e-03, -2.8874e-04, 0.0, 0.0),
    10: (0.3147, -1.0113e-01, 3.4159e-02, -1.9996e-02, 1.1927e-02, -3.4881e-03, 4.6072e-04, -2.1983e-05, 0.0, 0.0),
    11: (46.468, -1.9551e-03, -1.9592e-02, 2.0016e-03, 1.0489e-03, -3.9281e-04, 1.045e-04, -2.04e-05, 2.1342e-06, -8.7482e-08),
    12: (-5.6513, 1.8822e-02, -2.3219e-02, 9.9597e-03, -2.2361e-03, 3.2393e-04, -3.4194e-05, 2.2632e-06, -3.9861e-08, -2.487e-09),
    13: (-3.1039, -1.0295e-01, 3.7757e-02, -4.2427e-03, -3.4199e-04, 1.5815e-04, -2.0637e-05, 1.4036e-06, -5.0465e-08, 7.5996e-10),
    14: (-13.053, -6.8742e-02, 2.8169e-02, -7.9684e-03, 1.4996e-03, -1.8937e-04, 1.5615e-05, -7.913e-07, 2.2081e-08, -2.5781e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10895716B2/embodiment-2")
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
