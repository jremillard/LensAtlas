"""US8576498B2/table-1: miniature camera lens, 5 elements, 4.16 mm, f/3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.16 / 3.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.713567, 0.567, (1.501, 56.4)),  # 1
    (-25.930948, 0.089, None),
    (INF, 0.0, None),  # 3: stop
    (3.729398, 0.345, (1.634, 23.8)),
    (1.539135, 0.249, None),  # 5
    (-7.090384, 0.947, (1.53, 55.8)),
    (-1.775592, 0.308, None),
    (100.0, 0.3, (1.634, 23.8)),
    (160.236834, 0.576, None),
    (10.289682, 0.719, (1.535, 56.3)),  # 10
    (1.735935, 0.405, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.38, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.904069, 8.57356e-03, 2.08151e-02, -1.64952e-02, 4.17866e-02, -1.53887e-02, 0.0, 0.0),
    2: (20.0, 3.14879e-02, 4.83939e-02, -2.79857e-02, -1.61557e-01, 1.78708e-01, 0.0, 0.0),
    4: (-6.76401, -1.33083e-01, 1.09647e-01, -2.52001e-01, 9.79423e-02, 6.82109e-02, 0.0, 0.0),
    5: (0.140445, -1.6638e-01, 9.27633e-02, -9.45802e-02, -7.84081e-02, 2.17772e-01, 0.0, 0.0),
    6: (14.0884, -7.29051e-02, -2.22736e-01, 6.33991e-01, -1.60572e+00, 1.09256e+00, 0.0, 0.0),
    7: (-1.34202, -1.28004e-01, -4.62429e-02, 1.77378e-02, 2.89116e-03, -3.02972e-02, 0.0, 0.0),
    8: (-100.0, -3.10278e-02, -6.90559e-02, 7.79599e-02, -2.02773e-02, -1.2108e-02, 6.54156e-03, 0.0),
    9: (100.0, -1.50569e-02, -3.78177e-02, 7.14367e-02, -4.66e-02, 1.2413e-02, -6.52488e-04, 0.0),
    10: (0.850521, -2.72257e-01, 6.26001e-02, 1.25585e-02, -9.07807e-03, -3.42448e-03, 6.53605e-06, 1.64052e-04),
    11: (-7.15144, -1.14728e-01, 3.842e-02, -9.14179e-03, 7.12124e-04, 5.76463e-05, -1.98624e-05, 1.43258e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8576498B2/table-1")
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
