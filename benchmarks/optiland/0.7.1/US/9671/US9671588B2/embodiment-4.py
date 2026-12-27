"""US9671588B2/embodiment-4: miniature camera lens, 6 elements, 4.05 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.05 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.983, 0.483, (1.639, 23.5)),  # 1
    (1.616, 0.216, None),
    (INF, -0.054, None),  # 3: stop
    (1.603, 0.635, (1.544, 55.9)),
    (-3.774, 0.05, None),  # 5
    (-8.904, 0.265, (1.639, 23.5)),
    (3.364, 0.476, None),
    (-76.136, 0.549, (1.639, 23.5)),
    (-10.908, 0.232, None),
    (-3.216, 0.45, (1.56, 48)),  # 10
    (-0.939, 0.11, None),
    (-10.24, 0.457, (1.535, 55.7)),
    (1.128, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.385, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.57523, -3.7779e-02, 9.2238e-03, -1.2136e-02, 1.0602e-02, -3.5836e-03, -1.642e-06, -5.0985e-07),
    2: (-2.1481, -8.5995e-02, 2.3775e-02, -3.6991e-02, 3.6436e-02, 4.6081e-07, 9.3737e-10, 3.2671e-10),
    4: (-5.1057, 3.7763e-02, -7.671e-02, -8.6875e-02, 3.952e-02, -1.7005e-07, -2.4239e-08, -3.5042e-09),
    5: (-2.0516, 6.4233e-02, -3.5241e-01, 2.6822e-01, -7.1191e-02, -3.7222e-05, 2.6821e-08, 5.0416e-09),
    6: (-71.165, 6.5837e-02, -3.2167e-01, 4.1527e-01, -1.5582e-01, 9.5053e-03, 3.5253e-05, 6.9823e-09),
    7: (3.7642, -9.9342e-03, -9.687e-03, -1.8667e-02, 2.2647e-01, -3.7548e-01, 2.4673e-01, -5.7653e-02),
    8: (89.919, 1.5752e-02, -3.5756e-01, 9.4123e-01, -1.5526e+00, 1.4931e+00, -7.757e-01, 1.6501e-01),
    9: (-20.465, 5.1742e-02, -3.6773e-01, 5.9434e-01, -6.0723e-01, 4.0608e-01, -1.5902e-01, 2.6042e-02),
    10: (2.9303, -1.5154e-01, 1.1369e-01, -1.4877e-01, 2.3795e-01, -1.5071e-01, 3.3077e-02, -9.6229e-04),
    11: (-2.7882, -1.0657e-01, 6.2159e-02, 3.7236e-02, -4.433e-02, 1.8291e-02, -3.792e-03, 3.231e-04),
    12: (10.183, -3.9771e-02, 7.8334e-02, -7.7804e-02, 3.5295e-02, -8.0761e-03, 9.2581e-04, -4.2687e-05),
    13: (-5.4912, -1.0047e-01, 6.2075e-02, -2.8959e-02, 8.2981e-03, -1.4363e-03, 1.3625e-04, -5.3431e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9671588B2/embodiment-4")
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
