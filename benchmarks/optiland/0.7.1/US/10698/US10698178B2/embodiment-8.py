"""US10698178B2/embodiment-8: miniature camera lens, 6 elements, 7.1 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.1 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.233, None),  # 1: stop
    (5.319, 0.559, (1.57, 59)),
    (-18.52, 0.1, None),
    (2.654, 0.809, (1.57, 59)),
    (31.693, 0.035, None),  # 5
    (12.541, 0.2, (1.584, 28.2)),
    (2.715, 0.459, None),
    (INF, 0.5, None),
    (-5.154, 0.193, (1.584, 28.2)),
    (-197.997, 1.545, None),  # 10
    (-12.049, 1.231, (1.68, 18.4)),
    (-2.247, 0.049, None),
    (-1.848, 0.22, (1.614, 26)),
    (-12.752, 0.3, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.591, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-10.859, 1.2267e-03, -6.4359e-03, 3.9047e-03, -1.8081e-04, -1.6811e-05, 0.0, 0.0, 0.0, 0.0),
    3: (50.55, -1.0014e-02, 1.6219e-03, 3.9234e-03, -5.0319e-04, 4.5493e-05, 0.0, 0.0, 0.0, 0.0),
    4: (-0.3695, -5.3019e-03, 1.13e-02, -7.6465e-03, 4.7816e-03, -1.1185e-03, -3.0479e-05, 0.0, 0.0, 0.0),
    5: (90.0, -9.3171e-02, 2.0503e-01, -2.2329e-01, 1.2836e-01, -4.0867e-02, 6.8293e-03, -4.8655e-04, 0.0, 0.0),
    6: (-90.0, -1.1213e-01, 2.4816e-01, -2.0661e-01, 7.5764e-02, -8.0305e-03, -8.816e-04, 0.0, 0.0, 0.0),
    7: (-28.516, 1.2435e-01, -1.8347e-01, 3.3139e-01, -3.3071e-01, 1.7052e-01, -3.5397e-02, 0.0, 0.0, 0.0),
    9: (-89.623, -3.298e-03, 9.548e-02, 1.1362e-03, -9.0395e-02, 8.3581e-02, -2.9014e-02, 0.0, 0.0, 0.0),
    10: (-90.0, 9.113e-02, -1.1693e-02, 1.4646e-01, -2.283e-01, 1.7611e-01, -5.9476e-02, 0.0, 0.0, 0.0),
    11: (87.422, -5.5646e-02, 2.2124e-02, -6.0377e-02, 4.1574e-03, 1.94e-01, -3.6034e-01, 3.0545e-01, -1.2807e-01, 2.15e-02),
    12: (-0.53481, 6.9092e-02, -1.1883e-01, -3.5742e-02, 2.7223e-01, -3.0003e-01, 1.5837e-01, -4.4634e-02, 6.4215e-03, -3.6845e-04),
    13: (-1.4833, 1.6868e-01, -2.8303e-01, 1.6218e-01, 1.3501e-01, -2.4628e-01, 1.4821e-01, -4.4941e-02, 6.9205e-03, -4.3165e-04),
    14: (40.241, 3.4255e-02, -1.0378e-01, 1.225e-01, -9.2247e-02, 4.6489e-02, -1.6007e-02, 3.5431e-03, -4.3755e-04, 2.2207e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10698178B2/embodiment-8")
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
