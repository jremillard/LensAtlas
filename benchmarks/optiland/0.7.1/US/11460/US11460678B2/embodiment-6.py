"""US11460678B2/embodiment-6: wide-angle lens, 7 elements, 1.76 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.76 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.845, 0.711, (1.545, 56.1)),  # 1
    (1.862, 0.962, None),
    (8.441, 0.65, (1.669, 19.5)),
    (-33.287, 0.091, None),
    (INF, 0.072, None),  # 5: stop
    (5.451, 0.925, (1.545, 56.1)),
    (-4.244, -0.016, None),
    (INF, 0.051, None),
    (4.435, 0.797, (1.544, 56)),
    (-2.985, 0.061, None),  # 10
    (-6.177, 0.4, (1.669, 19.5)),
    (2.799, 0.068, None),
    (1.691, 0.96, (1.544, 56)),
    (-5.051, 0.55, None),
    (20.16, 0.575, (1.669, 19.5)),  # 15
    (2.827, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.374, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-82.89, 5.2491e-02, -1.8614e-02, 4.8902e-03, -8.752e-04, 9.9051e-05, -6.3147e-06, 1.7437e-07, 0.0, 0.0),
    2: (-1.1355, 2.114e-01, -1.6749e-01, 3.6646e-01, -5.2424e-01, 4.4864e-01, -2.018e-01, 3.5276e-02, 0.0, 0.0),
    3: (0.0, -1.8019e-02, 8.2753e-03, -3.0868e-02, 6.4032e-02, -1.6144e-01, 1.5726e-01, -5.2672e-02, 0.0, 0.0),
    4: (90.0, 1.0006e-01, 3.2499e-02, -1.3058e-01, 1.1552e-01, -8.0611e-02, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 1.3123e-01, 2.5537e-02, -8.8161e-02, 2.3623e-04, 3.6963e-02, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -1.0896e-01, 4.2967e-01, -4.9368e-01, 2.2341e-01, 2.1153e-01, -3.3006e-01, 1.2312e-01, 0.0, 0.0),
    9: (0.0, -1.2165e-01, 4.4614e-01, -6.772e-01, 7.0929e-01, -5.0799e-01, 2.2238e-01, -4.4531e-02, 0.0, 0.0),
    10: (-90.0, 3.0648e-01, -2.2705e+00, 4.7561e+00, -5.6106e+00, 3.8481e+00, -1.4058e+00, 2.0912e-01, 0.0, 0.0),
    11: (5.4051, 7.786e-01, -3.7161e+00, 8.9475e+00, -1.5892e+01, 2.151e+01, -2.1342e+01, 1.415e+01, -5.435e+00, 8.9988e-01),
    12: (-1.0, 6.0973e-02, -7.3577e-01, 1.3519e+00, -1.3196e+00, 7.0076e-01, -1.6818e-01, 2.7978e-03, 3.8563e-03, 0.0),
    13: (-5.9904, -1.0587e-01, 1.1362e-02, -3.2658e-01, 1.0605e+00, -1.4602e+00, 1.0861e+00, -4.5464e-01, 1.0097e-01, -9.2792e-03),
    14: (0.0, -8.1411e-03, 4.3112e-02, -3.2344e-01, 5.46e-01, -4.4559e-01, 2.0096e-01, -5.0456e-02, 6.4258e-03, -3.0229e-04),
    15: (0.0, -7.0789e-02, 2.7566e-02, -4.5787e-01, 7.443e-01, -5.5903e-01, 2.3603e-01, -5.8959e-02, 8.3253e-03, -5.1846e-04),
    16: (0.0, 1.4838e-02, -2.0892e-01, 1.8139e-01, -8.1402e-02, 2.2101e-02, -3.7851e-03, 4.015e-04, -2.4155e-05, 6.3103e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11460678B2/embodiment-6")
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
