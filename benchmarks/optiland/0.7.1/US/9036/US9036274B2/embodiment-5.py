"""US9036274B2/embodiment-5: miniature camera lens, 5 elements, 2.27 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.27 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.115, None),  # 1: stop
    (1.128, 0.31, (1.544, 55.9)),
    (2.135, 0.173, None),
    (1.627, 0.22, (1.634, 23.8)),
    (0.849, 0.056, None),  # 5
    (2.192, 0.545, (1.544, 55.9)),
    (-0.953, 0.204, None),
    (-0.448, 0.269, (1.544, 55.9)),
    (-0.659, 0.038, None),
    (0.838, 0.378, (1.53, 55.8)),  # 10
    (0.657, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.334, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.18519, -5.0087e-04, 6.0828e-01, -1.7697e+00, 3.4368e+00, -9.1654e-01, -5.0795e-01, 0.0),
    3: (-25.382, -7.9953e-02, 2.467e-01, 7.6747e-01, -6.051e+00, 6.4154e+00, -2.0671e-01, 0.0),
    4: (-27.256, -9.3106e-01, -3.3339e-01, 1.6954e+00, -5.2558e+00, -6.0982e+00, 2.8639e-02, 0.0),
    5: (-5.2383, -7.3957e-01, 4.3517e-01, -2.982e-01, -1.2683e+00, -2.474e+00, 5.5951e+00, 0.0),
    6: (-11.801, -1.8012e-01, -4.4315e-01, 6.1118e-02, 1.3638e+00, 1.2264e+00, -1.7114e+00, -1.666e+00),
    7: (-0.035884, -2.2399e-01, 4.0456e-01, -7.9709e-01, 1.0187e+00, 4.063e+00, -1.7059e+00, 0.0),
    8: (-2.6015, -4.3943e-01, -5.5463e-01, 1.8471e+00, -9.0437e-01, 1.7734e+00, 2.5663e+00, -4.5309e+00),
    9: (-0.83984, 6.0659e-01, -8.1358e-01, 3.1289e-01, 6.797e-01, 1.336e-01, -2.0977e-01, 1.5293e-01),
    10: (-6.7867, -5.1464e-01, 9.8498e-02, -1.2423e-01, 1.799e-02, 1.1649e-01, 1.7476e-01, -1.417e-01),
    11: (-4.3335, -3.2566e-01, 1.5042e-01, -5.888e-02, 8.0608e-03, 2.9196e-03, -2.921e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9036274B2/embodiment-5")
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
