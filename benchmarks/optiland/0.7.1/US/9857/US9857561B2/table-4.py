"""US9857561B2/table-4: miniature camera lens, 7 elements, 2.763 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.763 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (130.5822496, 3.939, (1.565, 58)),  # 1
    (7.278509985, 9.451, None),
    (-17.66440611, 2.603, (1.535, 56.27)),
    (8.370809186, 2.053, None),
    (20.37465012, 15.819, (1.632, 23.4)),  # 5
    (-19.95174543, 0.108, None),
    (INF, 2.133, None),  # 7: stop
    (10.85026245, 6.094, (1.565, 58)),
    (-10.71471328, 0.452, None),
    (-13.66763612, 1.827, (1.65, 21.4)),  # 10
    (10.35381552, 0.506, None),
    (11.35610266, 4.319, (1.565, 58)),
    (-32.59728424, 2.195, None),
    (7.759623755, 7.333, (1.565, 58)),
    (350.4753833, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.14, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (17.59242, 1.747754e-06, 3.948545e-10, 3.275799e-13, 2.007732e-15, -2.97937e-18, -6.733758e-21),
    2: (-0.4980913, -1.189706e-04, -1.293372e-06, 2.232795e-09, -4.012966e-11, 1.257977e-13, -6.917372e-15),
    3: (-1.64397, -2.052826e-05, 4.947911e-07, 1.997731e-09, -4.995064e-11, 6.5067e-14, 6.797845e-16),
    4: (-0.129223, 4.979002e-05, -4.933232e-06, -2.712839e-08, -9.501982e-11, -4.398428e-13, 1.799819e-17),
    5: (0.8729284, 3.246274e-06, -2.852501e-07, -2.561061e-08, -9.743345e-11, 4.38753e-12, -2.02375e-17),
    6: (-0.8075872, -1.599833e-05, 3.875868e-06, -8.541873e-08, 2.094474e-09, -1.520418e-13, 1.377574e-19),
    8: (-1.002847, -4.345583e-05, 1.802133e-06, 3.303118e-08, -1.259436e-09, 1.013915e-13, 4.46694e-21),
    9: (-0.1026137, 1.255468e-05, 2.3308e-06, -2.929648e-08, 9.988231e-12, 1.067792e-13, 1.007909e-19),
    10: (-2.114927, -5.573839e-05, -4.853576e-06, -2.113128e-08, 2.178573e-09, -8.988106e-13, 2.269496e-20),
    11: (0.4165474, -1.068939e-04, -3.047461e-06, -2.317088e-08, 5.081578e-10, 1.138909e-12, 1.464971e-20),
    12: (-1.172174, 8.534339e-05, 3.672603e-06, 1.896435e-08, -9.810565e-10, 3.646537e-12, 2.730651e-20),
    13: (4.378821, 1.35469e-04, 5.599197e-07, 1.327e-07, 1.893144e-09, -5.650398e-11, -2.803379e-20),
    14: (-0.4415192, -2.085456e-04, -6.621819e-07, -1.529382e-08, 3.309129e-10, -1.751859e-11, -2.610281e-19),
    15: (24.51324, 5.190541e-04, -1.961146e-05, -5.452717e-08, 7.198368e-09, -4.871694e-19, 2.554616e-20),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9857561B2/table-4")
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
