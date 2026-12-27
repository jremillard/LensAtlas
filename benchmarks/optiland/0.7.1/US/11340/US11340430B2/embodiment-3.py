"""US11340430B2/embodiment-3: wide-angle lens, 9 elements, 4.37 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 4.37 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.308, 0.307, (1.544, 56)),  # 1
    (-4.02, 0.392, None),
    (INF, -0.362, None),
    (1.819, 0.585, (1.554, 48)),
    (3.043, 0.351, None),  # 5
    (INF, 0.067, None),  # 6: stop
    (-122.91, 0.25, (1.582, 30.2)),
    (57.096, 0.056, None),
    (-82.68, 0.695, (1.544, 56)),
    (-2.551, 0.03, None),  # 10
    (-27.114, 0.25, (1.669, 19.4)),
    (-7.359, 0.05, None),
    (-7.038, 0.25, (1.669, 19.4)),
    (8.229, 0.585, None),
    (-3.873, 0.355, (1.669, 19.4)),  # 15
    (-5.448, 0.092, None),
    (-4.216, 0.93, (1.544, 56)),
    (-1.029, 0.078, None),
    (5.029, 0.576, (1.559, 40.4)),
    (0.994, 1.0, None),  # 20
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.276, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-27.605, 4.323e-02, -1.1289e-02, 6.6762e-03, -2.2968e-03, 4.5163e-04, -3.5887e-05, 0.0, 0.0, 0.0),
    2: (-17.003, 7.5283e-02, -3.5253e-02, 2.7773e-02, -1.2927e-02, 3.5466e-03, -4.0603e-04, 0.0, 0.0, 0.0),
    4: (0.37466, -6.8422e-02, 4.61e-02, -4.7179e-02, 2.7307e-02, -9.6095e-03, 6.983e-04, 0.0, 0.0, 0.0),
    5: (-13.225, -1.3774e-02, 1.1404e-02, -1.0375e-02, 1.0794e-03, -1.8226e-03, 8.3651e-04, 0.0, 0.0, 0.0),
    7: (0.0, -5.7229e-02, 5.5294e-02, -6.3097e-02, 6.5118e-02, -4.8355e-02, 1.474e-02, 0.0, 0.0, 0.0),
    8: (0.0, -5.6244e-02, 9.1441e-02, -4.8442e-03, -6.4169e-02, 4.0956e-02, -7.2519e-03, 0.0, 0.0, 0.0),
    9: (0.0, -2.8896e-02, 7.2705e-02, -3.0977e-02, -2.2148e-02, 1.6116e-02, -3.5511e-03, 0.0, 0.0, 0.0),
    10: (-17.707, -1.6643e-01, 1.1345e-01, 3.4243e-02, -2.0102e-01, 1.8585e-01, -7.4357e-02, 1.1038e-02, 0.0, 0.0),
    11: (32.297, -2.06e-02, -1.8363e-01, 3.9111e-01, -3.9788e-01, 1.8298e-01, -3.3286e-02, 9.9649e-04, 0.0, 0.0),
    12: (7.5739, 3.112e-01, -9.8179e-01, 1.3113e+00, -9.4369e-01, 3.7563e-01, -7.6535e-02, 6.101e-03, 0.0, 0.0),
    13: (4.4512, 3.0721e-01, -9.558e-01, 1.158e+00, -7.4071e-01, 2.6595e-01, -5.0236e-02, 3.8393e-03, 0.0, 0.0),
    14: (16.42, 1.4198e-02, -1.836e-01, 2.3441e-01, -1.6689e-01, 6.8778e-02, -1.5419e-02, 1.4511e-03, 0.0, 0.0),
    15: (-1.3318, -5.4244e-02, 6.1368e-02, -1.6746e-01, 2.039e-01, -1.3491e-01, 5.0577e-02, -1.0069e-02, 8.2886e-04, 0.0),
    16: (0.0, -1.5305e-01, 2.1608e-01, -2.5954e-01, 2.0134e-01, -1.0209e-01, 3.3223e-02, -6.5329e-03, 6.9828e-04, -3.0997e-05),
    17: (0.5579, -1.7101e-01, 2.3063e-01, -1.7387e-01, 8.2664e-02, -2.5556e-02, 5.1504e-03, -6.5033e-04, 4.6476e-05, -1.4294e-06),
    18: (-3.9132, -1.0023e-01, 4.8726e-02, -9.0677e-03, -2.0182e-03, 1.9703e-03, -5.7877e-04, 8.4738e-05, -6.2339e-06, 1.8361e-07),
    19: (-15.265, -5.601e-02, 1.2793e-02, -1.9254e-03, 2.1611e-04, -1.7214e-05, 9.4184e-07, -3.4903e-08, 8.2794e-10, -9.7308e-12),
    20: (-4.7672, -3.2736e-02, 7.2151e-03, -1.0843e-03, 9.6135e-05, -4.2968e-06, -2.6256e-09, 9.7083e-09, -4.0099e-10, 5.2589e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17, 9: 19}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11340430B2/embodiment-3")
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
