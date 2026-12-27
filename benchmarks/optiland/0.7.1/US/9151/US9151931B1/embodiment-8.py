"""US9151931B1/embodiment-8: miniature camera lens, 5 elements, 3.7 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.7 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.97, 0.408, (1.535, 55.7)),  # 1
    (-7.917, -0.046, None),
    (INF, 0.156, None),  # 3: stop
    (5.829, 0.267, (1.639, 23.5)),
    (1.93, 0.603, None),  # 5
    (188.386, 0.561, (1.535, 55.7)),
    (-26.953, 0.318, None),
    (1.87, 0.518, (1.544, 55.9)),
    (95.651, 0.64, None),
    (-2.316, 0.3, (1.535, 55.7)),  # 10
    (6.331, 0.3, None),
    (INF, 0.175, (1.517, 64.2)),
    (INF, 0.376, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0316, -3.9343e-02, 1.7385e-01, -9.0515e-01, 2.5398e+00, -4.5346e+00, 4.2615e+00, -1.68e+00),
    2: (-1.0, -1.0419e-04, -6.4773e-02, 7.1221e-02, -1.3759e-01, -8.675e-02, 1.2564e-01, 5.0635e-03),
    4: (-1.0, 1.7293e-04, -1.8857e-02, 1.1784e-01, -3.2119e-01, 1.6744e-01, 2.0728e-01, -1.5123e-01),
    5: (-1.8704, -2.2609e-02, 3.5183e-01, -1.1159e+00, 1.8444e+00, -1.4337e+00, 2.4869e-01, 1.707e-01),
    6: (-1.0, -8.0419e-02, 1.0124e-01, -1.5709e-01, 1.8883e-01, -1.1282e-01, 3.3104e-02, -3.6611e-03),
    7: (-1.0, -2.6917e-01, 1.981e-01, -1.8583e-01, 1.2896e-01, -5.2334e-02, 1.5181e-02, -2.0442e-03),
    8: (-7.1093, -1.0254e-01, 1.398e-01, -1.8631e-01, 1.3775e-01, -7.1449e-02, 2.0669e-02, -2.3174e-03),
    9: (3.8766, -6.9935e-02, 1.5166e-01, -1.3029e-01, 6.5421e-02, -2.1196e-02, 3.7656e-03, -2.7214e-04),
    10: (0.34465, -2.2277e-01, 2.5995e-01, -1.5439e-01, 8.6344e-02, -3.3936e-02, 6.9354e-03, -5.5309e-04),
    11: (-7.3762, -1.0057e-01, 5.2951e-02, -1.8926e-02, 4.406e-03, -6.6907e-04, 5.9706e-05, -2.4728e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9151931B1/embodiment-8")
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
