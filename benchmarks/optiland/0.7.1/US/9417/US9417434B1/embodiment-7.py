"""US9417434B1/embodiment-7: miniature camera lens, 6 elements, 5.43 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.43 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.262, 1.191, (1.535, 56.3)),  # 1
    (-16.107, -0.031, None),
    (INF, 0.301, None),  # 3: stop
    (-63.442, 0.269, (1.65, 21.4)),
    (4.703, 0.663, None),  # 5
    (-66.007, 1.15, (1.535, 56.3)),
    (-4.381, 0.49, None),
    (-0.804, 0.26, (1.544, 55.9)),
    (-0.875, 0.258, None),
    (3.924, 0.783, (1.65, 21.4)),  # 10
    (2.092, 0.312, None),
    (-4.307, 0.415, (1.544, 55.9)),
    (-3.258, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.181, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.02747, -6.8108e-03, -3.9368e-03, 8.747e-04, -2.8673e-03, 1.2838e-03, -3.1687e-04),
    2: (-1.0, -2.8828e-02, 3.9041e-03, -8.7414e-05, -4.3409e-03, 2.6285e-03, -3.066e-04),
    4: (-50.0, -3.3169e-02, 5.4677e-02, -2.4714e-02, 9.9343e-03, -5.2551e-03, 3.1779e-03),
    5: (-19.396, 6.3344e-03, 4.3019e-02, -1.179e-02, -3.0491e-03, 6.9705e-03, -8.2555e-04),
    6: (-1.0, -4.9689e-02, -1.0108e-02, 2.4009e-03, -4.4825e-03, -9.9832e-04, 9.9886e-04),
    7: (5.6024, -3.4335e-02, -8.7504e-03, -2.7721e-03, 9.8013e-04, -7.3293e-04, 4.1223e-04),
    8: (-2.2081, 1.8335e-02, -5.5665e-02, 2.3173e-02, -9.4115e-03, 3.1226e-03, -3.2523e-04),
    9: (-2.5208, 2.8191e-02, -3.1295e-02, 1.1784e-02, -1.3298e-03, -3.0321e-04, 6.1252e-05),
    10: (1.9247, -7.3774e-02, 1.0722e-02, -3.7324e-03, 5.2242e-04, 1.8578e-05, -8.4158e-06),
    11: (-25.208, -4.0467e-02, -1.1065e-03, 2.3545e-03, -6.5147e-04, 7.5664e-05, -3.0847e-06),
    12: (-1.4997, 2.2475e-03, 3.3807e-03, -1.1233e-03, 3.8984e-05, 1.8236e-05, -1.4701e-06),
    13: (-90.0, 4.0939e-02, -9.9468e-03, 9.2307e-04, 1.4718e-06, -7.4206e-06, 4.1419e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9417434B1/embodiment-7")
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
