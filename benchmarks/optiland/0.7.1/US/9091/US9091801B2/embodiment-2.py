"""US9091801B2/embodiment-2: miniature camera lens, 5 elements, 3.82 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.82 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (1.974, 0.566, (1.544, 55.9)),
    (-7.569, 0.1, None),
    (-2.244, 0.358, (1.64, 23.3)),
    (-1.97, 0.1, None),  # 5
    (4.325, 0.264, (1.65, 21.4)),
    (1.888, 0.563, None),
    (6.437, 0.524, (1.53, 55.8)),
    (3.08, 0.267, None),
    (1.632, 0.879, (1.535, 55.7)),  # 10
    (1.538, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.235, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.2128, -1.0947e-02, 4.1866e-02, -4.0302e-01, 6.3384e-01, -5.0798e-01, -2.9605e-02),
    3: (-1.0, -2.0657e-01, -9.1089e-02, 8.8187e-01, -2.0878e+00, 1.6257e+00, -2.668e-01),
    4: (4.714, -3.9139e-02, 3.2752e-01, 1.9975e-01, -1.4284e+00, 1.3379e+00, 0.0),
    5: (0.27851, 1.722e-01, 1.1475e-01, -4.3344e-01, 2.288e-01, 4.0452e-02, 0.0),
    6: (-0.70121, 1.7596e-02, -5.2832e-03, -2.4984e-01, 2.7943e-01, -7.5201e-02, 0.0),
    7: (-6.2164, -1.4894e-02, 8.3736e-02, -1.0249e-01, -2.8949e-02, 1.6974e-01, -8.1199e-02),
    8: (-1.0, -3.9036e-02, 3.6838e-02, -6.7145e-02, 5.6836e-02, -3.1027e-02, 6.001e-03),
    9: (-10.0, -1.8798e-01, 1.4859e-01, -5.876e-02, 9.0031e-03, 8.5157e-04, -3.4542e-04),
    10: (-1.463, -2.7911e-01, 4.9914e-02, 1.2857e-02, -3.4909e-03, -1.16e-04, 3.4856e-05),
    11: (-0.81118, -1.8074e-01, 5.5222e-02, -1.5819e-02, 3.1924e-03, -3.9272e-04, 2.0669e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9091801B2/embodiment-2")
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
