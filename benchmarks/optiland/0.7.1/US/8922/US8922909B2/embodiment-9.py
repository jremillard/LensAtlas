"""US8922909B2/embodiment-9: miniature camera lens, 5 elements, 3.69 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.69 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.187, None),  # 1: stop
    (1.52, 0.387, (1.543, 56.5)),
    (29.242, 0.085, None),
    (3.037, 0.2, (1.634, 23.8)),
    (1.437, 0.253, None),  # 5
    (-60.133, 0.344, (1.53, 55.8)),
    (-2.482, 0.297, None),
    (-0.638, 0.264, (1.543, 56.5)),
    (-1.185, 0.085, None),
    (1.904, 1.154, (1.535, 55.7)),  # 10
    (-1000.0, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.079, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.84942, -1.4163e-02, -1.1809e-02, 2.2841e-02, -1.1506e-01, 2.0941e-01, -2.2684e-01, 7.1392e-02),
    3: (5.0, 9.7591e-03, 1.529e-02, 1.0224e-01, -3.0889e-01, 2.8111e-01, -2.2442e-01, 7.2363e-02),
    4: (-51.195, -1.5521e-02, 4.9094e-02, -3.6905e-02, -1.6298e-02, -4.0517e-02, 2.105e-02, 3.3764e-03),
    5: (-7.6806, 7.4081e-02, 2.3565e-02, -3.5074e-01, 1.5375e+00, -2.9438e+00, 2.6926e+00, -9.1648e-01),
    6: (5.0, -7.4291e-02, 3.5861e-03, 2.6136e-03, -4.593e-02, -4.0887e-02, 2.9846e-01, -1.9688e-01),
    7: (3.1219, 3.7833e-02, -1.3905e-01, 4.5473e-01, -6.7082e-01, 6.2922e-01, -2.2794e-01, 2.7383e-02),
    8: (-3.3345, -2.1195e-01, 2.5214e-01, -4.2494e-02, -3.8403e-02, 8.531e-03, 2.4778e-02, -1.5273e-02),
    9: (-0.6752, 7.8531e-02, 1.4509e-02, 3.1277e-02, -4.728e-03, -4.997e-03, -7.8422e-04, 1.533e-03),
    10: (-37.148, -1.1881e-01, 6.0938e-02, -2.9963e-02, 1.0496e-02, -1.6264e-03, 7.2885e-05, -2.6697e-06),
    11: (-14.95, -5.9456e-02, 1.519e-02, -4.2929e-03, 5.3201e-04, 6.0534e-06, -1.182e-05, 7.9535e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8922909B2/embodiment-9")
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
