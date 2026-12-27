"""US8395853B2/table-22: miniature camera lens, 5 elements, 2.95 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.95 / 3.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.820541, 0.353, (1.535, 56.3)),  # 1
    (0.947146, 1.018, None),
    (INF, 0.131, None),  # 3: stop
    (14.450033, 0.534, (1.633, 23.4)),
    (-5.590577, 0.077, None),  # 5
    (2.673688, 1.067, (1.678, 55.2)),
    (-1.986754, 0.119, None),
    (-1.618068, 0.397, (1.633, 23.4)),
    (5.720008, 0.628, None),
    (2.525736, 0.767, (1.53, 55.8)),  # 10
    (-24.209402, 1.0, None),
    (INF, 0.3, (1.516, 64.1)),
    (INF, 0.6, None),
    (INF, 0.4, (1.516, 64.1)),
    (INF, 0.786, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.02743, -2.18346e-04, -5.15389e-03, 1.23118e-03, -5.96436e-04, 0.0),
    2: (-1.17071, 1.54129e-01, -4.15248e-03, 2.13766e-01, -2.67983e-01, 1.30021e-01),
    4: (0.0, 2.73381e-02, 8.45374e-03, 2.98734e-02, -7.84155e-02, 0.0),
    5: (-10.0006, -7.96653e-03, 4.18244e-03, 1.78839e-02, -2.97213e-02, 0.0),
    6: (0.0335653, 3.63328e-03, 1.73742e-03, -5.03317e-03, 0.0, 0.0),
    7: (-0.233931, -4.04899e-03, 3.79021e-03, -2.21949e-03, -1.2186e-03, 0.0),
    8: (-1.10297, 1.98493e-03, -6.00284e-03, 1.05007e-04, -2.98894e-03, 0.0),
    9: (6.84803, 2.80835e-03, 1.7725e-02, -1.2663e-03, -4.83561e-04, 0.0),
    10: (-5.86084, 2.78935e-02, -2.47399e-03, 5.67226e-04, -1.87051e-04, 0.0),
    11: (-1.0, 4.70263e-02, 2.88925e-03, -8.41144e-04, -1.98662e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8395853B2/table-22")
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
