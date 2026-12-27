"""US12422650B2/embodiment-4: miniature camera lens, 5 elements, 2.39 mm, f/2.39. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.39 / 2.39

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.3194, 1.04, (1.545, 56.1)),  # 1
    (-2.5113, 0.192, None),
    (INF, 0.012, None),  # 3: stop
    (INF, 2.0, (1.793, 47.6)),
    (INF, 0.1, None),  # 5
    (INF, 0.043, None),
    (1.787, 0.982, (1.534, 56)),
    (-3.2043, -0.275, None),
    (INF, 0.335, None),
    (11.2322, 0.4, (1.686, 18.4)),  # 10
    (1.6612, 0.2, None),
    (7.1523, 0.932, (1.587, 28.3)),
    (1.9684, 0.1, None),
    (0.5875, 0.3, (1.686, 18.4)),
    (0.7862, 0.32, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.407, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A22
    1: (4.20213, 2.5754534e-02, -5.7634697e-02, 4.8836667e-01, -1.6203949e+00, 3.4372598e+00, -4.2370555e+00, 2.800464e+00, -7.3574851e-01, 0.0, 0.0),
    2: (6.74602, 3.2026843e-02, -1.0796339e-01, 1.2877939e+00, -6.1403112e+00, 1.8802062e+01, -3.5292899e+01, 3.7583044e+01, -1.7154202e+01, 0.0, 0.0),
    7: (-1.66874, -1.9555172e-02, -5.7307298e-03, -6.3893534e-02, 2.5612157e-01, -6.230302e-01, 7.8068544e-01, -5.1024214e-01, 1.3349537e-01, 0.0, 0.0),
    8: (4.62542, -1.2342879e-01, 1.1510415e+00, -3.1618788e+00, 4.6509303e+00, -4.1801707e+00, 2.2938031e+00, -7.1216691e-01, 9.7061782e-02, 0.0, 0.0),
    10: (76.2134, -2.8009284e-01, 1.3640047e+00, -3.0148273e+00, 3.4674505e+00, -2.0995043e+00, 5.2302197e-01, 4.6843087e-02, -3.4348163e-02, 0.0, 0.0),
    11: (-5.19635, -9.6267836e-02, 5.6549003e-01, -4.0156032e-01, -1.1499835e+00, 2.5992042e+00, -2.2222517e+00, 8.9134683e-01, -1.3848739e-01, 0.0, 0.0),
    12: (20.9495, 1.0949524e-01, 6.6334199e-02, 7.2934256e-02, -2.0718294e-01, -1.7557321e-01, 6.7391291e-01, -6.290865e-01, 2.6052707e-01, -4.1877773e-02, 0.0),
    13: (-81.208, -1.0117025e+00, 4.3734062e+00, -1.4613762e+01, 3.72344e+01, -6.7667167e+01, 8.5284796e+01, -7.2019143e+01, 3.8533688e+01, -1.1714362e+01, 1.5303121e+00),
    14: (-4.3676, 3.8685856e-01, -1.5031964e+00, 7.6509358e-01, 1.5022129e+00, -2.9531723e+00, 2.5504403e+00, -1.3053266e+00, 3.7986547e-01, -4.731604e-02, 0.0),
    15: (-1.91692, 3.2454713e-01, -2.3868897e+00, 4.4012661e+00, -4.7438271e+00, 3.3224246e+00, -1.519824e+00, 4.3420777e-01, -6.922084e-02, 4.5457277e-03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 7, 3: 10, 4: 12, 5: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12422650B2/embodiment-4")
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
