"""US8514501B2/table-18: miniature camera lens, 5 elements, 3.31 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.31 / 3

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.31085, 0.442, (1.514, 56.8)),  # 1
    (-4.0762, -0.02, None),
    (INF, 0.1, None),  # 3: stop
    (-2.446, 0.245, (1.64, 23.3)),
    (-10.101, 0.34, None),  # 5
    (-14.0617, 0.283, (1.633, 23.4)),
    (11.1894, 0.295, None),
    (-1.85574, 0.55, (1.53, 55.8)),
    (-0.76259, 0.255, None),
    (-7.2758, 0.413, (1.53, 55.8)),  # 10
    (1.09693, 0.6, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.213, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-8.77105, 4.38208e-01, -8.89115e-01, 1.37276e+00, -1.90471e+00, 2.99002e-01, 1.8933e-01, 0.0),
    2: (-11.3116, -4.53144e-02, 2.16e-02, -6.74127e-01, 1.48864e+00, -2.49119e+00, 1.4164e+00, 0.0),
    4: (-3.74458, 7.02633e-02, 1.79622e-01, -3.04547e-01, -1.15662e+00, 5.14232e+00, -4.5167e+00, 0.0),
    5: (0.00000000000000355924, -7.16653e-02, 7.52481e-02, 3.40572e-01, -2.23739e+00, 2.91541e+00, 0.0, 0.0),
    6: (-1.05604, -7.23848e-01, 8.64379e-01, -4.1633e+00, 1.07077e+01, -9.84271e+00, -1.14526e+00, 0.0),
    7: (-27.0479, -5.30665e-01, 1.01036e+00, -3.25401e+00, 7.90551e+00, -9.77023e+00, 6.63087e+00, -2.13177e+00),
    8: (-6.39098, -2.93797e-01, 3.74082e-01, -1.23422e+00, 1.63687e+00, -3.35134e-01, -2.92172e-01, 0.0),
    9: (-3.21139, -3.95754e-01, 4.62806e-01, -6.27331e-01, 4.1472e-01, -5.9552e-02, -3.86527e-03, 0.0),
    10: (-26.0822, -2.92312e-01, 1.4548e-01, -2.20558e-02, -3.67585e-02, 2.48943e-02, 0.0, 0.0),
    11: (-7.72773, -2.18602e-01, 1.56041e-01, -8.89911e-02, 3.07823e-02, -6.03298e-03, 5.00638e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8514501B2/table-18")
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
