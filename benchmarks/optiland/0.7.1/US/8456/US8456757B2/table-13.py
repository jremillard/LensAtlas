"""US8456757B2/table-13: miniature camera lens, 5 elements, 4.23 mm, f/2.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.23 / 2.52

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.217, None),  # 1: stop
    (1.57505, 0.627, (1.544, 55.9)),
    (-12.2308, 0.1, None),
    (14.7059, 0.265, (1.634, 23.8)),
    (1.80923, 0.244, None),  # 5
    (3.0484, 0.276, (1.634, 23.8)),
    (3.6149, 0.525, None),
    (-7.5733, 1.05, (1.544, 55.9)),
    (-1.04286, 0.419, None),
    (-1.0135, 0.32, (1.544, 55.9)),  # 10
    (-15.528, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.284, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.565475, 2.32351e-02, 2.85015e-02, -3.10285e-02, 4.86893e-02, -3.59765e-02, 3.26164e-03),
    3: (-1.0, 1.34557e-01, -1.28051e-01, 5.85884e-02, -9.57932e-02, 7.06223e-02, -3.8381e-02),
    4: (-90.0, 1.06961e-01, -1.40594e-01, 2.66714e-02, -9.55417e-02, 7.51827e-02, -2.38276e-02),
    5: (-10.4714, 1.86674e-01, -1.24335e-01, 5.69635e-02, 5.97039e-03, -3.57068e-02, 4.00795e-02),
    6: (-43.3121, 4.69114e-02, -9.99646e-02, 9.72164e-02, -1.68423e-02, -8.05848e-03, 1.6503e-04),
    7: (-46.3235, 1.28324e-02, -4.36522e-03, -2.442e-02, 2.38416e-02, 1.2677e-02, -1.01834e-02),
    8: (14.4798, -9.77702e-02, 5.82959e-02, 2.98358e-03, -1.43213e-02, 8.86338e-04, 1.40737e-03),
    9: (-0.841292, 8.9097e-02, -3.941e-02, 3.59292e-02, -8.80877e-03, -2.46154e-06, 1.18587e-04),
    10: (-2.37959, 8.96719e-02, -3.38498e-02, 7.13487e-03, -7.16485e-04, 1.69567e-05, 1.25119e-06),
    11: (-1.0, 2.79255e-02, -2.08348e-02, 4.14541e-03, -3.26433e-04, -2.55539e-05, 4.56094e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8456757B2/table-13")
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
