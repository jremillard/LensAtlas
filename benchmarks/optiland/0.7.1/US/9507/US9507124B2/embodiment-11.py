"""US9507124B2/embodiment-11: wide-angle lens, 4 elements, 1.29 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.29 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.489, 0.23, (1.667, 33)),  # 1
    (0.841, 0.981, None),
    (INF, 0.07, None),  # 3: stop
    (-14.867, 0.571, (1.535, 55.7)),
    (-1.774, 0.208, None),  # 5
    (2.467, 0.643, (1.535, 55.7)),
    (-0.647, 0.07, None),
    (-5.573, 0.257, (1.639, 23.5)),
    (1.269, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.494, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.037986, 9.4314e-01, -1.3994e+00, 3.455e+00, -3.8413e+00, 1.488e+00, 0.0, 0.0),
    2: (-1.5987, 1.6429e+00, -1.9602e-01, 4.4986e+00, -7.6489e+00, -2.3286e+00, 0.0, 0.0),
    4: (90.0, -7.299e-01, -3.818e+00, 2.9683e+01, -2.9404e+02, 6.2334e+02, -7.0874e+02, 0.0),
    5: (7.0162, -7.2315e-01, -1.7864e+00, 6.2935e+00, -1.0942e+01, 3.9044e+00, -1.7012e+00, 0.0),
    6: (-25.982, -9.3657e-02, -1.2417e+00, 2.7546e-02, 2.0019e+00, -9.1187e-01, 2.5721e-01, 0.0),
    7: (-6.4484, -1.5255e-01, -1.9975e+00, 5.2011e+00, -6.2973e+00, 2.9616e+00, -1.1138e-01, 0.0),
    8: (39.438, 1.1767e+00, -9.657e+00, 2.4038e+01, -2.7661e+01, 1.1376e+01, 4.5134e+00, -4.0926e+00),
    9: (-10.782, 4.7639e-01, -3.8157e+00, 9.7803e+00, -1.3697e+01, 1.1082e+01, -4.8026e+00, 8.5274e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9507124B2/embodiment-11")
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
