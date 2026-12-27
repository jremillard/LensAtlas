"""US9851534B2/embodiment-5: miniature camera lens, 5 elements, 2.235 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.235 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.021575, None),  # 1: stop
    (2.77865, 0.428111, (1.565, 58)),
    (-3.13322, 0.266153, None),
    (-0.62603, 0.2, (1.65, 21.4)),
    (-0.71438, 0.05, None),  # 5
    (1.22315, 0.222233, (1.565, 58)),
    (1.31193, 0.345874, None),
    (-2.00887, 0.539374, (1.565, 58)),
    (-0.73957, 0.376755, None),
    (-1.00738, 0.221743, (1.65, 21.4)),  # 10
    (-20.0, 0.1, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.399757, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-7.99142, -1.6669e-01, 1.02722e-01, -3.3431e+00, 6.65787e+00, 5.74827e+00, -4.22341e+01),
    3: (-4.24192, -4.47564e-01, -4.69434e-01, 1.21399e+00, -5.97802e+00, 1.50111e+01, -1.74337e+01),
    4: (-0.888444, 5.13471e-02, 1.64426e+00, -4.428e+00, 1.26191e+01, -3.05813e+01, 2.70921e+01),
    5: (-0.984164, 8.21572e-02, 1.45754e+00, -4.89701e-01, -4.53862e+00, 5.08335e+00, -1.27778e+00),
    6: (-15.787249, 1.26874e-01, -3.28325e-01, 2.47475e-01, 1.30786e-01, -6.0237e-01, 3.48094e-01),
    7: (-12.912034, -1.06416e-01, 9.17856e-02, -1.19557e-01, 1.48308e-01, -2.17718e-01, 1.07526e-01),
    8: (1.133182, -1.77492e-01, 2.79443e-01, 1.25483e-01, -5.83854e-02, -9.92883e-02, 4.95034e-02),
    9: (-1.55392, -1.3211e-01, 1.05931e-01, 6.32175e-02, 9.93323e-03, 2.62301e-02, -1.99292e-02),
    10: (-0.427047, 3.98307e-01, -1.48294e-01, -5.64466e-02, 1.96098e-03, 7.21207e-03, 1.28124e-02),
    11: (-0.129932, 7.9149e-02, -7.67527e-02, 8.38386e-04, 4.65567e-03, 1.1889e-03, -4.9227e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9851534B2/embodiment-5")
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
