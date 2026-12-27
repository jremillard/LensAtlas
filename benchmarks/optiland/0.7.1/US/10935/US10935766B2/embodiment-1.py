"""US10935766B2/embodiment-1: wide-angle lens, 7 elements, 2.36 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.36 / 1.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (-16.974, 0.3, (1.511, 56.8)),  # 1
    (2.424, 0.272, None),
    (1.258, 0.29, (1.566, 37.4)),
    (2.182, 0.423, None),
    (INF, -0.02, None),  # 5: stop
    (6.697, 0.787, (1.544, 55.9)),
    (-3.464, 0.114, None),
    (-54.776, 0.581, (1.544, 55.9)),
    (-2.933, 0.133, None),
    (-0.971, 0.22, (1.669, 19.5)),  # 10
    (-1.935, 0.025, None),
    (1.474, 0.61, (1.544, 55.9)),
    (47.915, 0.409, None),
    (1.025, 0.348, (1.607, 26.6)),
    (0.766, 0.602, None),  # 15
    (INF, 0.18, (1.517, 64.2)),
    (INF, 0.229, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-50.0, 7.6555e-02, -3.9397e-02, 1.8155e-02, -6.0373e-03, 1.2525e-03, -1.3802e-04, 6.0166e-06, 0.0, 0.0),
    2: (-1.2477, -2.7541e-02, -3.7648e-02, 2.7666e-02, -8.307e-03, 1.3078e-03, -1.0718e-04, 3.6141e-06, 0.0, 0.0),
    3: (-0.98688, -2.0557e-03, -1.7625e-01, 5.7755e-01, -1.4481e+00, 1.7539e+00, -9.7972e-01, 2.0571e-01, 0.0, 0.0),
    4: (-3.2633, 2.4531e-01, -5.0315e-01, 2.2602e+00, -6.1009e+00, 9.5301e+00, -7.8513e+00, 2.9183e+00, 0.0, 0.0),
    6: (17.574, 7.4093e-03, -3.8738e-02, 7.0073e-02, -7.7479e-02, -8.8165e-03, 0.0, 0.0, 0.0, 0.0),
    7: (-89.911, -4.476e-01, 5.2664e-01, -7.141e-01, 5.934e-01, -2.2753e-01, 0.0, 0.0, 0.0, 0.0),
    8: (72.894, -2.3304e-01, 6.7585e-02, -9.679e-02, 1.8498e-01, 3.69e-02, -2.6941e-01, 1.3232e-01, 0.0, 0.0),
    9: (-1.3456, -2.2934e-01, -5.231e-03, 1.2297e-01, -3.0852e-01, 4.1684e-01, -2.8666e-01, 7.9155e-02, 0.0, 0.0),
    10: (-1.9299, -7.8246e-02, -2.7391e-02, 3.7173e-01, -5.7213e-01, 2.7004e-01, 1.9379e-02, -2.9134e-02, 0.0, 0.0),
    11: (-0.55112, -1.7024e-01, 2.2726e-01, 1.0139e-01, -3.667e-01, 2.9458e-01, -1.0186e-01, 1.322e-02, 0.0, 0.0),
    12: (-5.8834, 1.9562e-02, 2.955e-02, -8.524e-02, 5.5252e-02, -1.7459e-02, 2.7363e-03, -1.6984e-04, 0.0, 0.0),
    13: (-90.0, 3.2411e-01, -2.7916e-01, 1.2248e-01, -3.2681e-02, 5.302e-03, -4.8278e-04, 1.8633e-05, 0.0, 0.0),
    14: (-1.561, -2.8949e-01, 1.6953e-01, -8.6011e-02, 3.7026e-02, -1.3159e-02, 3.491e-03, -6.0351e-04, 5.8479e-05, -2.3793e-06),
    15: (-2.1829, -2.172e-01, 1.6316e-01, -9.4168e-02, 3.8661e-02, -1.0914e-02, 2.0321e-03, -2.3593e-04, 1.5383e-05, -4.2871e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10935766B2/embodiment-1")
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
