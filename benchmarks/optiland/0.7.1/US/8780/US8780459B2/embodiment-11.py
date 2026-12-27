"""US8780459B2/embodiment-11: miniature camera lens, 5 elements, 2.98 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.98 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.02, None),  # 1: stop
    (2.909, 0.403, (1.569, 56.1)),
    (4.357, 0.06, None),
    (2.518, 0.484, (1.543, 56.5)),
    (-44.444, 0.289, None),  # 5
    (11.547, 0.253, (1.634, 23.8)),
    (3.298, 0.342, None),
    (-2.116, 0.674, (1.53, 55.8)),
    (-0.854, 0.061, None),
    (2.254, 0.682, (1.53, 55.8)),  # 10
    (0.817, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.204, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-38.4, 1.1242e-01, -4.0906e-01, 5.9949e-01, -8.2047e-01, 3.9776e-01, -3.2414e-02),
    3: (-1.0, -2.9642e-01, -2.9212e-02, -2.7431e-01, 5.0119e-01, -2.2325e-01, 1.1862e-01),
    4: (-5.182, -1.7417e-01, -1.1832e-01, 2.2519e-02, -4.8501e-01, 8.7918e-01, -3.3908e-01),
    5: (-1.0, -1.2281e-01, -1.4618e-01, 1.4674e-01, -6.0701e-01, 6.6974e-01, -2.3052e-01),
    6: (-50.0, -4.0489e-01, -9.9765e-02, -1.9481e-01, 6.5524e-01, -3.0822e-01, 0.0),
    7: (-1.7053, -1.4886e-01, -1.1114e-01, 1.7294e-01, -3.1104e-02, -1.5487e-02, 0.0),
    8: (-2.0583, 1.0631e-01, 2.8015e-02, -2.5787e-01, 2.638e-01, -1.1441e-01, 1.7851e-02),
    9: (-2.4792, -1.7748e-01, 1.9885e-01, -1.7516e-01, 7.0287e-02, 8.3272e-03, -6.0386e-03),
    10: (-2.0269, -6.667e-02, 1.7253e-03, 6.5008e-03, -1.2044e-03, -8.8583e-05, 2.5866e-05),
    11: (-4.2237, -7.7485e-02, 3.2508e-02, -1.0065e-02, 1.773e-03, -1.5936e-04, 5.2894e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8780459B2/embodiment-11")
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
