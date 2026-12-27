"""US11460678B2/embodiment-12: wide-angle lens, 7 elements, 1.4 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.4 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.371, 0.883, (1.545, 56)),  # 1
    (2.728, 0.962, None),
    (4.63, 0.761, (1.639, 23.3)),
    (-39.481, 0.094, None),
    (INF, 0.013, None),  # 5: stop
    (-66.068, 0.482, (1.549, 50.1)),
    (-1.998, -0.037, None),
    (INF, 0.108, None),
    (8.533, 0.569, (1.544, 56)),
    (-3.367, 0.223, None),  # 10
    (-1.791, 0.3, (1.698, 16.3)),
    (-9.598, 0.069, None),
    (1.526, 1.023, (1.544, 56)),
    (-15.845, 0.275, None),
    (4.285, 0.489, (1.698, 16.3)),  # 15
    (2.884, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.363, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-29.48, 6.9773e-02, -3.0688e-02, 1.0756e-02, -2.731e-03, 4.8331e-04, -5.7653e-05, 4.4058e-06, -1.944e-07, 3.7683e-09),
    2: (-0.18916, 3.6577e-01, -3.2297e-01, 1.6873e-01, 5.4341e-01, -1.3548e+00, 1.4381e+00, -8.2134e-01, 2.4153e-01, -2.8436e-02),
    3: (0.0, -4.5815e-02, -7.0788e-02, 1.4613e-01, -3.6273e-01, 5.6774e-01, -5.4537e-01, 3.1859e-01, -9.4581e-02, 8.0962e-03),
    4: (90.0, 1.0392e-01, -6.6686e-01, 9.7906e+00, -8.5629e+01, 4.8023e+02, -1.6977e+03, 3.6638e+03, -4.398e+03, 2.2517e+03),
    6: (0.0, 8.9802e-02, -2.6985e-01, 7.9047e+00, -1.26e+02, 1.1184e+03, -5.828e+03, 1.7816e+04, -2.9581e+04, 2.0605e+04),
    7: (0.0, 1.1496e-02, -3.6642e-01, 2.4589e+00, -1.9179e+01, 1.1166e+02, -4.1068e+02, 9.0794e+02, -1.0976e+03, 5.5744e+02),
    9: (0.0, 2.0535e-02, -2.6333e-02, -1.0833e+00, 7.5383e+00, -2.577e+01, 5.2924e+01, -6.503e+01, 4.3712e+01, -1.2267e+01),
    10: (-43.253, -6.3421e-03, -1.7412e+00, 9.5998e+00, -3.5459e+01, 8.439e+01, -1.3037e+02, 1.2708e+02, -7.1063e+01, 1.7366e+01),
    11: (0.27154, 5.5018e-01, -3.05e+00, 9.1285e+00, -1.6989e+01, 1.4784e+01, 1.2545e+00, -1.3978e+01, 1.0919e+01, -2.7405e+00),
    12: (-1.0, 1.4955e-01, -1.5509e+00, 4.8206e+00, -8.3826e+00, 8.8921e+00, -5.8637e+00, 2.3283e+00, -5.0023e-01, 4.3628e-02),
    13: (-7.4623, -1.763e-01, 7.7467e-02, -1.9162e-02, 1.6858e-01, -3.3232e-01, 2.8081e-01, -1.2462e-01, 2.8688e-02, -2.7014e-03),
    14: (0.0, -2.2408e-01, 5.2224e-01, -1.1364e+00, 1.3902e+00, -9.7216e-01, 4.0228e-01, -9.7437e-02, 1.2714e-02, -6.8434e-04),
    15: (0.0, -2.9782e-01, 4.8328e-01, -1.2261e+00, 1.6524e+00, -1.2266e+00, 5.359e-01, -1.3849e-01, 1.9662e-02, -1.1835e-03),
    16: (0.0, 2.0802e-02, -2.5969e-01, 2.5151e-01, -1.2508e-01, 3.7291e-02, -6.9345e-03, 7.8914e-04, -5.037e-05, 1.3841e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11460678B2/embodiment-12")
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
