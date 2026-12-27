"""US9733453B2/embodiment-8: miniature camera lens, 6 elements, 5.29 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.29 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.087, 0.743, (1.535, 55.7)),  # 1
    (11.903, 0.097, None),
    (INF, -0.047, None),  # 3: stop
    (2.928, 0.24, (1.65, 21.4)),
    (1.837, 0.342, None),  # 5
    (4.144, 0.379, (1.544, 55.9)),
    (5.202, 0.611, None),
    (16.443, 0.329, (1.544, 55.9)),
    (103.606, 0.3, None),
    (-1.441, 0.555, (1.544, 55.9)),  # 10
    (-1.724, 0.05, None),
    (1.671, 0.84, (1.535, 55.7)),
    (1.619, 0.7, None),
    (INF, 0.23, (1.517, 64.2)),
    (INF, 1.073, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.052837, 2.8041e-03, -6.6677e-04, -2.4322e-04, -2.0312e-04, 4.8687e-05, -1.1089e-04, 0.0),
    2: (-0.94668, -2.3222e-02, 1.6633e-02, -1.3221e-02, 5.2374e-03, -5.7527e-04, -1.494e-04, 0.0),
    4: (-1.5122, -6.8809e-02, 3.171e-02, -8.0359e-03, -3.8994e-03, 7.2594e-03, -2.2801e-03, 0.0),
    5: (-3.63, 5.6129e-03, 4.3967e-03, 6.4871e-03, -3.2787e-03, 2.0834e-03, 0.0, 0.0),
    6: (-26.033, 1.577e-02, -2.0481e-02, 9.4949e-03, -5.8495e-03, 2.5421e-03, -2.5135e-05, 0.0),
    7: (-0.90029, -3.3707e-02, 3.5016e-03, 5.7737e-04, -4.3598e-03, 2.7293e-03, 0.0, 0.0),
    8: (-5.2362, -7.7652e-02, -1.298e-02, -9.1439e-03, 1.0824e-03, 1.9955e-03, 7.8069e-04, -3.9539e-04),
    9: (-1.0, -2.3664e-02, -2.7795e-02, 6.2559e-03, 1.0674e-03, -3.348e-04, -2.8716e-05, 0.0),
    10: (-9.0208, -1.6899e-02, 2.6009e-03, 5.378e-03, -2.0378e-03, -3.9073e-05, 3.1019e-05, 4.1488e-06),
    11: (-0.71677, 1.4495e-02, -6.2902e-03, 3.2647e-03, 4.2474e-04, -9.1349e-05, -3.4603e-05, 4.7956e-06),
    12: (-7.1978, -6.1583e-02, 1.5541e-02, -5.0315e-03, 1.3597e-03, -2.0268e-04, 1.5114e-05, -4.4886e-07),
    13: (-4.7664, -3.7575e-02, 6.9135e-03, -1.2797e-03, 1.6848e-04, -1.4686e-05, 7.447e-07, -1.6293e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9733453B2/embodiment-8")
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
