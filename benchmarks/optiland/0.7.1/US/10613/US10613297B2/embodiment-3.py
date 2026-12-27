"""US10613297B2/embodiment-3: miniature camera lens, 6 elements, 4.39 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.39 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.238, None),  # 1: stop
    (2.187, 0.481, (1.545, 56.1)),
    (6.844, 0.15, None),
    (6.018, 0.273, (1.642, 22.5)),
    (5.492, 0.333, None),  # 5
    (-24.943, 0.738, (1.66, 20.4)),
    (6.203, 0.11, None),
    (-78.966, 1.0, (1.545, 56.1)),
    (-1.714, 0.218, None),
    (6.874, 0.326, (1.614, 26)),  # 10
    (7.476, 0.875, None),
    (-14.471, 0.301, (1.534, 55.9)),
    (2.286, 0.3, None),
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.633, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.00011582, -2.3414e-03, 9.2808e-03, -1.5176e-02, 1.3942e-02, -8.1587e-03, -2.0895e-08, -5.9073e-10),
    3: (19.758, -7.8117e-02, 1.8522e-02, 1.1199e-01, -2.0101e-01, 1.235e-01, -2.7943e-02, 0.0),
    4: (23.992, -1.6128e-01, 1.1104e-01, 7.8543e-02, -2.1307e-01, 1.3348e-01, -2.9448e-02, 0.0),
    5: (-90.0, -6.9427e-02, 8.1053e-03, 1.9911e-01, -3.2778e-01, 2.1049e-01, -5.9008e-02, 0.0),
    6: (83.881, -1.369e-01, 1.275e-02, 7.7215e-02, -1.7974e-01, 1.6176e-01, -7.2756e-02, 2.2338e-03),
    7: (-90.0, -7.8992e-03, -9.8427e-02, 1.2761e-01, -7.1056e-02, 1.6633e-02, -6.2711e-04, -2.2155e-04),
    8: (2.6067, 4.01e-02, -1.402e-01, 1.5857e-01, -8.4941e-02, 2.1948e-02, -2.1802e-03, 0.0),
    9: (-0.69242, 1.1256e-02, -3.4758e-02, 5.5625e-02, -4.8493e-02, 2.3126e-02, -5.7788e-03, 6.1833e-04),
    10: (11.565, -1.0251e-01, 3.7825e-02, 4.6327e-03, -1.4268e-02, 4.6239e-03, -4.5154e-04, 0.0),
    11: (4.6665, -9.4723e-02, 4.4249e-02, -4.1352e-03, -7.8987e-03, 3.3964e-03, -5.1711e-04, 2.7369e-05),
    12: (-6.4215, -1.4326e-01, 4.3042e-02, -5.0854e-03, -1.5634e-03, 9.2151e-04, -1.9136e-04, 1.4746e-05),
    13: (-0.40342, -1.4089e-01, 5.0156e-02, -1.5539e-02, 3.2714e-03, -4.2904e-04, 3.0961e-05, -9.5491e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10613297B2/embodiment-3")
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
