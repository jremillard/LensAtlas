"""US10914919B2/embodiment-5: miniature camera lens, 7 elements, 5.16 mm, f/1.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.16 / 1.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.802, 1.15, (1.545, 56.1)),  # 1
    (74.008, 0.169, None),
    (INF, 0.016, None),  # 3: stop
    (5.17, 0.171, (1.669, 19.5)),
    (2.321, 0.239, None),  # 5
    (4.039, 0.283, (1.639, 23.5)),
    (2.906, 0.487, None),
    (5.736, 0.17, (1.65, 21.5)),
    (10.098, 0.225, None),
    (-32.405, 0.477, (1.672, 18.8)),  # 10
    (-11.605, 0.559, None),
    (1.468, 0.21, (1.544, 55.9)),
    (1.261, 0.759, None),
    (-4.156, 0.224, (1.688, 18.7)),
    (23.323, 0.2, None),  # 15
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.096, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.2233, -1.3189e-03, 8.1261e-03, -4.6979e-03, 1.6757e-03, -2.3387e-04, 0.0, 0.0),
    2: (90.0, 3.3393e-03, 2.9399e-02, -3.553e-02, 1.8264e-02, -4.4644e-03, 4.2774e-04, 0.0),
    4: (-12.05, -1.5486e-01, 3.6134e-01, -4.1314e-01, 2.5943e-01, -8.313e-02, 1.0667e-02, 0.0),
    5: (-6.2067, -1.2599e-01, 3.7204e-01, -3.426e-01, 1.5716e-01, -1.8838e-02, -3.4426e-11, 0.0),
    6: (-3.077, -5.0804e-02, 1.0663e-01, -4.304e-02, -3.7915e-02, 4.4183e-02, -1.0429e-02, 0.0),
    7: (2.2536, -3.4732e-02, -1.3205e-03, 1.9021e-02, -6.5942e-02, 4.7626e-02, -1.2843e-02, -2.538e-12),
    8: (-20.644, -1.5598e-01, 4.2419e-01, -1.3581e+00, 2.1403e+00, -2.0129e+00, 1.0438e+00, -2.2926e-01),
    9: (-82.589, -1.0881e-01, 1.9323e-01, -3.7535e-01, 3.84e-01, -2.1175e-01, 6.6851e-02, -1.0019e-02),
    10: (64.809, -9.199e-02, 1.4797e-01, -5.4784e-02, -2.053e-03, 5.7973e-03, -1.0455e-03, 0.0),
    11: (29.767, -1.1298e-01, 1.3834e-01, -8.545e-02, 3.6216e-02, -8.1674e-03, 6.6188e-04, 0.0),
    12: (-6.2542, -2.0578e-01, 2.7083e-02, 3.0995e-02, -1.4586e-02, 9.0016e-04, 7.3096e-04, -1.2664e-04),
    13: (-2.2861, -2.9949e-01, 2.0063e-01, -1.077e-01, 3.8473e-02, -8.4194e-03, 9.7877e-04, -4.2359e-05),
    14: (-47.019, -3.4828e-01, 5.3646e-01, -3.7176e-01, 1.4006e-01, -2.9859e-02, 3.3992e-03, -1.6066e-04),
    15: (66.425, -4.8078e-01, 6.0017e-01, -3.6283e-01, 1.2333e-01, -2.4119e-02, 2.5429e-03, -1.1203e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10914919B2/embodiment-5")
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
