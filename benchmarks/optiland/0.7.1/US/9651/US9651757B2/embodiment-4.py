"""US9651757B2/embodiment-4: miniature camera lens, 5 elements, 3.688 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.688 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (1.661715, 0.613259, (1.535, 56.1)),
    (9.5, 0.03841, None),
    (4.410298, 0.3, (1.643, 22.5)),
    (2.095114, 0.3, None),  # 5
    (2.565918, 0.333326, (1.535, 56.1)),
    (4.292405, 0.502411, None),
    (-2.11857, 0.471949, (1.535, 56.1)),
    (-0.92632, 0.158316, None),
    (4.440027, 0.502104, (1.535, 56.1)),  # 10
    (0.963795, 0.340348, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.709877, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-5.64626, 1.40603e-01, -9.40997e-02, -1.1317e-02, 1.87365e-01, -4.06461e-01, 3.99062e-01, -2.29569e-01, 5.85201e-02, 0.0),
    3: (-37.4029, -2.43992e-01, 6.85672e-01, -7.86656e-01, -7.48882e-01, 2.37324e+00, -1.9376e+00, 5.4709e-01, 0.0, 0.0),
    4: (-108.126, -1.05391e-01, 3.72195e-01, 1.79723e-01, -2.21677e+00, 3.53652e+00, -2.28768e+00, 5.41358e-01, 0.0, 0.0),
    5: (-10.153, -1.39433e-02, 3.0469e-01, -4.48499e-01, 6.08376e-01, -8.55515e-01, 8.3662e-01, -3.2394e-01, 0.0, 0.0),
    6: (-20.731, -4.00093e-02, 6.41498e-02, -8.91312e-01, 2.41287e+00, -3.28858e+00, 2.2524e+00, -5.89713e-01, 0.0, 0.0),
    7: (10.198, -5.81996e-02, -1.53316e-01, 1.52353e-01, -2.37631e-01, 2.42492e-01, -1.60049e-01, 5.73563e-02, 0.0, 0.0),
    8: (1.28599, 1.7835e-01, -4.57068e-01, 1.65829e+00, -4.08668e+00, 6.41709e+00, -6.35179e+00, 3.79979e+00, -1.24581e+00, 1.71017e-01),
    9: (-3.10422, -2.2301e-02, -1.886e-01, 7.08455e-01, -1.22197e+00, 1.28265e+00, -8.06529e-01, 2.93593e-01, -5.70956e-02, 4.59424e-03),
    10: (-82.1767, -2.04418e-01, 2.01606e-01, -2.03429e-01, 1.48407e-01, -6.64032e-02, 1.81506e-02, -2.98191e-03, 2.71548e-04, -1.05608e-05),
    11: (-6.39094, -1.28257e-01, 8.64602e-02, -4.9827e-02, 1.96872e-02, -5.28849e-03, 9.72957e-04, -1.21454e-04, 9.53845e-06, -3.5466e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9651757B2/embodiment-4")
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
