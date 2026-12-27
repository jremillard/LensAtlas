"""US9958645B2/embodiment-6: miniature camera lens, 6 elements, 3.81 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.81 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.465, 0.487, (1.544, 56)),  # 1
    (-100.0, -0.03, None),
    (INF, 0.08, None),  # 3: stop
    (-92.497, 0.233, (1.633, 23.4)),
    (3.494, 0.297, None),  # 5
    (9.353, 0.317, (1.544, 56)),
    (25.741, 0.349, None),
    (-3.854, 0.3, (1.583, 30.2)),
    (-9.18, 0.077, None),
    (2.766, 0.542, (1.544, 56)),  # 10
    (2.921, 0.183, None),
    (1.537, 0.633, (1.544, 56)),
    (1.327, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.347, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.60222, 4.367e-03, 7.5789e-03, -5.7965e-02, -7.052e-02, 1.0975e-01, -1.4337e-01, 0.0),
    2: (85.952, -1.5095e-01, 4.7403e-01, -1.124e+00, 1.6291e+00, -1.6595e+00, 7.3746e-01, 0.0),
    4: (-90.0, -1.4067e-01, 8.3802e-01, -1.8809e+00, 2.9039e+00, -2.6733e+00, 1.1132e+00, 0.0),
    5: (4.5965, -5.3163e-02, 4.4921e-01, -9.9246e-01, 1.8079e+00, -1.8595e+00, 8.705e-01, 0.0),
    6: (-89.073, -1.4212e-01, -3.2944e-02, 1.0634e-01, -3.4447e-01, 4.565e-01, -6.321e-02, 0.0),
    7: (-62.534, -1.6575e-01, 3.1342e-01, -1.0541e+00, 1.7968e+00, -1.835e+00, 1.0118e+00, -1.6717e-01),
    8: (6.1864, -1.7675e-01, 6.6994e-01, -9.6952e-01, 7.0582e-01, -3.0633e-01, 5.6119e-02, 0.0),
    9: (-6.9513, -3.4704e-01, 6.3543e-01, -5.457e-01, 2.4606e-01, -5.2953e-02, 2.7744e-03, 4.2184e-04),
    10: (1.2681, -1.5035e-01, 7.9889e-02, -1.1264e-01, 7.5525e-02, -2.5765e-02, 4.6998e-03, -3.8754e-04),
    11: (-26.746, 6.1329e-02, -6.3873e-02, 1.3195e-02, 3.9339e-03, -3.3845e-03, 7.9197e-04, -6.1775e-05),
    12: (-2.0816, -3.9478e-01, 3.0284e-01, -1.4365e-01, 3.9799e-02, -6.2406e-03, 5.1651e-04, -1.7612e-05),
    13: (-1.1182, -3.2041e-01, 1.8703e-01, -8.0653e-02, 2.1788e-02, -3.4209e-03, 2.8412e-04, -9.6181e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9958645B2/embodiment-6")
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
