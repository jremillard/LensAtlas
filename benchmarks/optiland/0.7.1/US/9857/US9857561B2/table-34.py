"""US9857561B2/table-34: miniature camera lens, 7 elements, 3.202 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.202 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (45.25194153, 1.179, (1.565, 58)),  # 1
    (6.530553663, 2.979, None),
    (28.45048651, 0.89, (1.565, 58)),
    (5.567945123, 2.258, None),
    (16.86317406, 13.161, (1.55, 56.5)),  # 5
    (-17.49057142, 0.0, None),
    (INF, 0.05, None),  # 7: stop
    (3.821831971, 2.811, (1.565, 58)),
    (-4.7192252, 0.686, None),
    (-3.886344092, 0.3, (1.65, 21.4)),  # 10
    (7.853851213, 0.493, None),
    (-16.45040823, 0.331, (1.607, 26.6)),
    (-9.416243867, 0.05, None),
    (10.04814497, 0.521, (1.565, 58)),
    (134.658046, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 2.991, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (4.758702, 6.227544e-06, 3.084494e-08, 2.405824e-10, 1.68139e-12, 5.93325e-15, -7.538093e-17),
    2: (-0.05889217, -4.117326e-04, -3.728783e-06, -1.816585e-08, 7.136442e-11, 1.326333e-12, -2.740915e-13),
    3: (-6.943469, -2.236683e-06, -2.6027e-08, -1.089998e-09, 2.869754e-12, -4.974101e-12, -8.53729e-14),
    4: (-0.05931587, 7.492048e-05, -3.594973e-06, -2.096298e-07, -1.256432e-08, -6.643498e-10, -7.544791e-12),
    5: (-11.96153, -2.173923e-04, -1.336542e-06, -6.065276e-09, -1.755005e-09, 1.305674e-10, -2.655221e-12),
    6: (-28.4677, 8.200135e-04, 2.531078e-04, -1.249497e-06, 5.139796e-06, 4.327953e-20, 8.231837e-25),
    8: (-0.06483847, -2.077686e-04, 1.819755e-05, -1.055843e-05, -5.65139e-06, -3.032302e-16, -7.192269e-24),
    9: (-0.1615455, -5.89757e-04, -1.825644e-04, 2.019382e-07, -5.333494e-06, -2.606537e-17, 8.064118e-25),
    10: (-1.254414, 2.278e-04, -6.332738e-04, -1.577314e-04, 6.144598e-07, -3.647167e-16, -2.699251e-24),
    11: (3.46361, 5.564271e-04, 2.397167e-04, -8.070753e-06, 7.661629e-06, -1.006614e-16, 2.566758e-22),
    12: (23.03942, -4.933293e-04, 1.095835e-04, 8.942415e-05, 1.242952e-05, -4.105671e-09, -5.014763e-22),
    13: (-18.93896, 1.732535e-03, 1.847862e-04, 1.970939e-05, 5.071654e-06, 2.954683e-09, 1.332088e-18),
    14: (-2.877868, -1.952076e-04, 5.07519e-06, 6.130407e-06, 4.96975e-07, 7.57822e-09, 7.114791e-12),
    15: (50.0, 5.340317e-04, 9.227855e-05, 1.629776e-05, -7.504117e-07, 3.011747e-09, -5.940679e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9857561B2/table-34")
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
