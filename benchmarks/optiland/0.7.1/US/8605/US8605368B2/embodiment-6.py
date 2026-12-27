"""US8605368B2/embodiment-6: miniature camera lens, 5 elements, 2.31 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.31 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.922997, 0.365, (1.544, 55.9)),  # 1
    (-5.810657, -0.012, None),
    (INF, 0.074, None),  # 3: stop
    (-1.526391, 0.189, (1.64, 23.3)),
    (-35.863714, 0.123, None),  # 5
    (1.640211, 0.206, (1.544, 55.9)),
    (2.433874, 0.265, None),
    (-1.648303, 0.447, (1.544, 55.9)),
    (-0.631354, 0.268, None),
    (-0.962606, 0.223, (1.544, 55.9)),  # 10
    (1.825646, 0.25, None),
    (INF, 0.1, (1.517, 64.2)),
    (INF, 0.198, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-5.32379, 7.15433e-01, -1.52508e+00, 1.28724e+00, -4.17695e+00, -1.32247e+01, 7.518e+00),
    2: (-50.0, -7.77584e-02, -4.48204e-01, -2.99897e+00, 7.21414e+00, -1.46516e+01, 1.65363e+01),
    4: (-22.4876, 2.5823e-01, 1.71026e+00, -6.63027e+00, 2.31563e+00, 4.87561e+01, -3.14111e+01),
    5: (-50.0, 5.75214e-01, 8.03187e-01, -1.03658e+00, -2.17338e+00, 1.64333e+01, 4.16906e+00),
    6: (-2.27818, -9.77036e-01, 6.11452e-02, 1.09427e+00, -4.42285e+00, 1.72965e+00, -8.46458e+00),
    7: (-1.0, -4.99005e-01, -5.67055e-01, 1.07027e+00, -1.09107e+00, 3.39896e+00, -4.4336e-01),
    8: (4.01294, 1.56732e-02, 7.77875e-01, -2.56143e+00, 5.33334e+00, -5.64747e+00, 4.17734e+00),
    9: (-3.26867, -4.53135e-01, 9.21776e-01, -1.14287e+00, 1.40492e+00, -7.54039e-01, -2.80816e-01),
    10: (-5.67756, -3.05516e-01, -3.55941e-02, 1.58903e-01, -1.76595e-01, -7.21212e-02, 1.37e-01),
    11: (-41.6639, -2.00179e-01, 8.81118e-02, -7.03322e-02, 2.36231e-02, -6.56404e-03, 1.0613e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8605368B2/embodiment-6")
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
