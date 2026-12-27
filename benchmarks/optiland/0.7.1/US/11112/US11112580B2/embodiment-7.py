"""US11112580B2/embodiment-7: miniature camera lens, 8 elements, 6.7 mm, f/1.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.7 / 1.58

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.914, None),  # 1: stop
    (2.841, 1.304, (1.544, 56)),
    (20.907, 0.038, None),
    (12.951, 0.25, (1.656, 21.3)),
    (5.589, 0.455, None),  # 5
    (INF, 0.194, None),
    (13.835, 0.25, (1.669, 19.5)),
    (10.834, 0.082, None),
    (INF, 0.04, None),
    (271.105, 0.615, (1.559, 40.4)),  # 10
    (105.117, 0.086, None),
    (17.42, 0.44, (1.544, 56)),
    (-40.611, 0.485, None),
    (-89.688, 0.431, (1.566, 37.4)),
    (8.231, 0.122, None),  # 15
    (2.152, 0.563, (1.553, 47.5)),
    (4.563, 1.208, None),
    (-12.127, 0.55, (1.544, 56)),
    (4.734, 0.45, None),
    (INF, 0.21, (1.517, 64.2)),  # 20
    (INF, 0.319, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0012025, -1.6396e-03, 2.4018e-03, -1.5808e-03, 6.3648e-04, -1.5492e-04, 2.1959e-05, -1.5587e-06, 0.0, 0.0),
    3: (12.336, -1.6009e-02, 1.4419e-02, -6.2499e-03, 1.3875e-03, -1.4069e-04, 3.7562e-06, 0.0, 0.0, 0.0),
    4: (3.4726, -2.0143e-02, 1.5129e-02, -5.1503e-03, 8.2981e-04, -1.2961e-05, -3.5012e-06, 0.0, 0.0, 0.0),
    5: (0.048386, -6.9152e-03, 6.4816e-03, -4.1039e-03, 2.3081e-03, -7.0678e-04, 9.5001e-05, 0.0, 0.0, 0.0),
    7: (11.951, -2.1885e-02, -7.5208e-03, 6.9962e-03, -4.6591e-03, 1.4433e-03, -1.5245e-04, 0.0, 0.0, 0.0),
    8: (14.359, -1.0608e-02, -1.9046e-02, 1.9077e-02, -1.0808e-02, 3.013e-03, -3.2428e-04, 5.055e-06, 0.0, 0.0),
    10: (0.0, 1.6508e-02, -3.8076e-02, 3.8166e-02, -2.061e-02, 5.842e-03, -8.0474e-04, 4.2473e-05, 0.0, 0.0),
    11: (-90.0, 5.9491e-02, -9.9538e-02, 7.0406e-02, -2.889e-02, 6.7005e-03, -8.1783e-04, 4.1571e-05, 0.0, 0.0),
    12: (0.0, 8.7795e-02, -1.1516e-01, 6.9752e-02, -2.3963e-02, 4.3398e-03, -3.5179e-04, 7.3097e-06, 0.0, 0.0),
    13: (-86.995, 3.984e-02, -4.0291e-02, 1.4298e-02, -8.9125e-04, -1.0396e-03, 3.4238e-04, -4.167e-05, 1.7978e-06, 0.0),
    14: (0.0, 4.8214e-02, -4.0153e-02, 1.8425e-02, -6.3534e-03, 1.4503e-03, -2.0105e-04, 1.4874e-05, -4.3673e-07, 0.0),
    15: (1.5027, -3.4353e-02, 6.2833e-03, 1.005e-03, -1.6917e-03, 6.3081e-04, -1.246e-04, 1.4634e-05, -9.7134e-07, 2.7886e-08),
    16: (-1.0, -6.1036e-02, 1.7715e-02, -8.3794e-03, 2.7611e-03, -5.842e-04, 7.5022e-05, -5.5487e-06, 2.1667e-07, -3.4645e-09),
    17: (0.0, 1.6088e-02, -2.0138e-02, 5.9465e-03, -1.0754e-03, 1.2221e-04, -8.5776e-06, 3.5916e-07, -8.1131e-09, 7.2942e-11),
    18: (0.0, -4.2629e-02, 6.0294e-03, -1.4976e-03, 4.2605e-04, -6.4039e-05, 5.3123e-06, -2.5134e-07, 6.4051e-09, -6.8537e-11),
    19: (-0.54892, -4.0208e-02, 6.4337e-03, -1.2425e-03, 1.9746e-04, -2.0298e-05, 1.2801e-06, -4.7698e-08, 9.5982e-10, -8.007e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 10, 5: 12, 6: 14, 7: 16, 8: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11112580B2/embodiment-7")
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
