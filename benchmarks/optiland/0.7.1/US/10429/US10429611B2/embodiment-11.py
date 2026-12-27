"""US10429611B2/embodiment-11: miniature camera lens, 7 elements, 4.03 mm, f/1.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.03 / 1.67

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.276, 0.565, (1.545, 56.1)),  # 1
    (7.541, 0.156, None),
    (INF, -0.106, None),  # 3: stop
    (3.042, 0.2, (1.66, 20.4)),
    (2.011, 0.318, None),  # 5
    (6.257, 0.725, (1.544, 56)),
    (-4.374, 0.285, None),
    (-2.432, 0.2, (1.566, 37.4)),
    (-4.447, 0.036, None),
    (2.465, 0.289, (1.544, 56)),  # 10
    (3.277, 0.481, None),
    (7.087, 0.537, (1.544, 56)),
    (-85.805, 0.372, None),
    (2.254, 0.483, (1.544, 56)),
    (1.161, 0.45, None),  # 15
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.267, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.0235, -3.54e-03, 5.4985e-02, -1.7106e-01, 2.8934e-01, -3.067e-01, 2.0274e-01, -8.1706e-02, 1.8341e-02, -1.7335e-03),
    2: (-56.131, -7.4258e-03, -2.952e-02, 2.1572e-01, -5.757e-01, 8.2586e-01, -7.1155e-01, 3.6919e-01, -1.0643e-01, 1.3174e-02),
    4: (-19.93, -9.9163e-03, -8.4924e-02, 4.92e-01, -1.3359e+00, 2.1473e+00, -2.1317e+00, 1.2803e+00, -4.2537e-01, 5.9826e-02),
    5: (-4.5475, -2.0583e-02, 5.7954e-04, 1.2423e-01, -2.6203e-01, 2.1971e-01, 3.3565e-03, -1.392e-01, 9.1089e-02, -1.8277e-02),
    6: (-90.0, 1.5016e-02, -2.8146e-02, -8.6595e-02, 2.9536e-01, -5.0008e-01, 4.6425e-01, -2.2006e-01, 3.4652e-02, 4.6719e-03),
    7: (-12.367, -7.9634e-02, -9.8048e-02, 2.8556e-01, -6.2325e-01, 9.2697e-01, -8.6796e-01, 4.8718e-01, -1.5046e-01, 1.9641e-02),
    8: (0.27703, 7.8255e-02, -3.4228e-01, 3.9753e-01, -1.8322e-01, 6.8742e-02, -9.1123e-02, 7.9223e-02, -3.0689e-02, 4.4897e-03),
    9: (-48.425, 3.2234e-02, -2.6579e-01, 3.5779e-01, -2.6871e-01, 1.645e-01, -9.9266e-02, 4.6581e-02, -1.2861e-02, 1.5151e-03),
    10: (0.1261, -2.7278e-02, -5.8791e-02, 1.8176e-01, -2.6751e-01, 2.3172e-01, -1.2967e-01, 4.5894e-02, -9.3079e-03, 8.1702e-04),
    11: (-5.9919, 2.968e-02, -6.4742e-02, 1.3584e-01, -1.4228e-01, 8.1493e-02, -2.7876e-02, 5.7292e-03, -6.5527e-04, 3.1952e-05),
    12: (-1.9665, 1.8749e-01, -2.7486e-01, 2.3671e-01, -1.6015e-01, 8.0977e-02, -2.8525e-02, 6.4001e-03, -8.0025e-04, 4.156e-05),
    13: (-20.0, 2.4933e-01, -2.2242e-01, 1.1301e-01, -3.8273e-02, 8.7589e-03, -1.3228e-03, 1.2522e-04, -6.7012e-06, 1.5454e-07),
    14: (-4.006, -1.3981e-01, 7.0574e-02, -3.7738e-02, 1.5681e-02, -4.0332e-03, 6.2944e-04, -5.8817e-05, 3.0492e-06, -6.7775e-08),
    15: (-1.3875, -2.6232e-01, 1.7391e-01, -8.6167e-02, 2.9339e-02, -6.6832e-03, 9.8577e-04, -8.9418e-05, 4.5089e-06, -9.6469e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10429611B2/embodiment-11")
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
