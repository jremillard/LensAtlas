"""US11598935B2/embodiment-5: wide-angle lens, 9 elements, 4.53 mm, f/1.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.53 / 1.98

ROWS = [  # radius, thickness, (index, Abbe number)
    (-50.872, 0.382, (1.639, 23.5)),  # 1
    (100.0, 0.03, None),
    (1.685, 0.611, (1.562, 44.6)),
    (2.237, 0.247, None),
    (INF, 0.088, None),  # 5: stop
    (13.336, 0.253, (1.634, 23.8)),
    (8.961, 0.05, None),
    (75.522, 0.748, (1.544, 56)),
    (-2.326, -0.391, None),
    (INF, 0.421, None),  # 10
    (-18.456, 0.25, (1.614, 26)),
    (-6.957, 0.05, None),
    (-12.343, 0.25, (1.65, 21.4)),
    (7.094, 0.768, None),
    (-4.522, 0.355, (1.705, 14)),  # 15
    (-6.475, 0.107, None),
    (-3.863, 0.897, (1.583, 30.2)),
    (-0.989, 0.035, None),
    (9.406, 0.596, (1.639, 23.5)),
    (1.082, 0.9, None),  # 20
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.218, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-16.081, 6.7229e-02, -3.6317e-02, 2.9144e-02, -1.7108e-02, 7.0669e-03, -1.8897e-03, 3.0099e-04, -2.37e-05, 4.6918e-07),
    2: (71.812, 6.559e-02, -4.2448e-02, 7.0982e-02, -7.9787e-02, 6.1373e-02, -3.0954e-02, 9.8612e-03, -1.7973e-03, 1.4093e-04),
    3: (0.054176, -3.411e-02, 1.7153e-03, 2.3154e-02, -3.1714e-02, 1.873e-02, -4.6745e-03, 0.0, 0.0, 0.0),
    4: (-4.7127, 1.7508e-02, -2.2438e-02, 1.0308e-01, -2.4983e-01, 3.3401e-01, -2.4471e-01, 7.5031e-02, 4.3152e-03, -5.6702e-03),
    6: (0.0, -5.6096e-02, 4.028e-03, -5.175e-02, 7.9068e-02, -6.643e-02, 2.1555e-02, 0.0, 0.0, 0.0),
    7: (0.0, -3.2926e-02, 1.2324e-02, -2.7326e-02, 2.465e-02, -2.5433e-02, 1.2896e-02, 0.0, 0.0, 0.0),
    8: (0.0, 2.5237e-03, 1.3082e-02, 1.1087e-02, -4.3027e-02, 2.7118e-02, -4.6812e-03, 0.0, 0.0, 0.0),
    9: (-12.545, -1.8397e-01, 1.8672e-01, -1.3617e-01, 3.1375e-02, 2.1095e-02, -1.619e-02, 2.9674e-03, 0.0, 0.0),
    11: (90.0, -4.1472e-02, -9.0251e-02, 1.852e-01, -2.2474e-01, 1.2399e-01, -3.2442e-02, 3.4895e-03, 0.0, 0.0),
    12: (14.745, 1.8443e-01, -5.4575e-01, 6.5479e-01, -4.8097e-01, 2.1222e-01, -5.0067e-02, 4.8492e-03, 0.0, 0.0),
    13: (17.147, 9.7863e-02, -3.3152e-01, 3.4346e-01, -1.7705e-01, 5.1249e-02, -7.989e-03, 5.2623e-04, 0.0, 0.0),
    14: (12.576, -7.1038e-02, 2.2294e-02, -2.578e-02, 3.697e-02, -2.9764e-02, 1.3262e-02, -3.3272e-03, 4.3836e-04, -2.2728e-05),
    15: (-0.87933, -1.7567e-02, -4.0173e-02, 3.4255e-02, -1.9719e-02, 6.9045e-03, -1.0062e-03, -9.599e-05, 3.3708e-05, 0.0),
    16: (0.0, -6.7046e-02, 4.477e-02, -3.7956e-02, 2.1727e-02, -8.9811e-03, 2.6769e-03, -5.0427e-04, 5.2068e-05, -2.2452e-06),
    17: (0.22456, -1.359e-01, 1.5013e-01, -9.9902e-02, 4.283e-02, -1.1893e-02, 2.1807e-03, -2.5843e-04, 1.8012e-05, -5.5997e-07),
    18: (-4.0153, -1.0399e-01, 6.6124e-02, -2.9882e-02, 9.4716e-03, -1.7485e-03, 1.6656e-04, -5.4852e-06, -2.2391e-07, 1.5019e-08),
    19: (-0.09537, -3.1252e-02, 1.0296e-03, 4.5799e-04, -7.8978e-05, 8.6236e-06, -7.7866e-07, 4.8963e-08, -1.725e-09, 2.5168e-11),
    20: (-5.8862, -2.6126e-02, 6.0695e-03, -1.2643e-03, 1.9832e-04, -2.2672e-05, 1.7537e-06, -8.5304e-08, 2.336e-09, -2.7202e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 11, 6: 13, 7: 15, 8: 17, 9: 19}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11598935B2/embodiment-5")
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
