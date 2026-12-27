"""US9933599B2/embodiment-5: miniature camera lens, 5 elements, 2.965 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.965 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.019307, None),  # 1: stop
    (2.32518, 0.391589, (1.565, 58)),
    (6.2087, 0.356032, None),
    (2.30554, 0.2, (1.64, 23.8)),
    (2.00575, 0.137045, None),  # 5
    (2.25476, 0.2, (1.64, 23.8)),
    (2.79286, 0.226114, None),
    (-1.81072, 0.829463, (1.565, 58)),
    (-0.9229, 0.05, None),
    (0.96176, 0.306547, (1.64, 23.8)),  # 10
    (0.62698, 1.0, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.533901, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (3.63052, -7.99869e-02, -9.08808e-03, -1.63867e-01, 1.76316e-01, -1.32913e-01, -1.64504e-04),
    3: (-12.293494, -9.05202e-02, -3.40233e-02, -7.21529e-02, 5.72237e-02, -2.63241e-02, 1.36678e-04),
    4: (-24.094771, 9.78941e-02, -2.89132e-01, 1.55063e-01, -2.56871e-01, 1.4562e-01, -5.36682e-05),
    5: (-17.675801, 5.46104e-02, -1.01862e-01, -6.49375e-02, -1.67143e-02, 3.22926e-03, 1.59164e-02),
    6: (-30.329465, -3.21792e-02, -3.27792e-01, 1.09665e-01, 3.06568e-01, -3.08904e-01, 9.34031e-02),
    7: (-0.279206, -1.283e-01, -3.98238e-02, -3.40218e-02, 1.85097e-01, -1.32945e-01, 3.00399e-02),
    8: (-20.319197, -1.06418e-01, 2.42999e-01, -1.63965e-02, -1.83401e-01, 1.28372e-01, -2.7057e-02),
    9: (-2.878216, -8.44667e-02, 1.4315e-02, 1.91965e-03, 6.59564e-03, 3.68701e-03, -1.98523e-03),
    10: (-5.265559, -5.09866e-02, -1.34701e-02, 4.43731e-03, 6.20683e-04, -8.28726e-04, 1.46033e-04),
    11: (-3.700792, -6.93837e-02, 1.0088e-02, -1.43012e-03, 5.3905e-06, 4.36688e-06, -2.92084e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9933599B2/embodiment-5")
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
