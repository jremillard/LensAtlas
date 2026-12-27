"""US8379324B2/table-16: miniature camera lens, 5 elements, 4.52 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.52 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.6223, 0.761, (1.544, 55.9)),  # 1
    (19.1939, 0.074, None),
    (INF, 0.022, None),  # 3: stop
    (7.2944, 0.272, (1.634, 23.8)),
    (2.39373, 0.541, None),  # 5
    (-7.962, 0.315, (1.634, 23.8)),
    (-78.153, 0.265, None),
    (-22.2029, 0.979, (1.544, 55.9)),
    (-1.21288, 0.588, None),
    (-1.15024, 0.335, (1.544, 55.9)),  # 10
    (-11.9474, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.332, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.616641, 2.09194e-02, 2.57408e-02, -3.76497e-02, 5.21943e-02, -3.18382e-02, 8.7993e-03, 0.0),
    2: (-1.0, -2.82463e-02, 5.82004e-02, -5.55134e-03, -7.12587e-02, 8.13985e-02, -2.98052e-02, 0.0),
    4: (-40.0, -8.44754e-02, 1.35747e-01, -8.27094e-02, 3.91735e-02, -9.45931e-02, 8.44375e-02, 0.0),
    5: (-1.0, -5.66286e-02, 9.98658e-02, -9.262e-03, -7.27534e-02, 6.97965e-02, -5.02081e-04, 0.0),
    6: (-30.8479, -2.19555e-01, 3.27024e-02, -9.91244e-02, 4.32878e-02, 1.48318e-02, 2.50102e-04, 0.0),
    7: (-1.0, -2.08737e-01, 1.09074e-01, -1.06581e-01, 6.97418e-02, -1.68393e-02, 2.57519e-03, 0.0),
    8: (96.4855, -1.03421e-01, 6.41224e-02, 1.06051e-02, -1.93391e-02, 6.34895e-03, -7.79704e-04, 0.0),
    9: (-0.735385, 5.23187e-02, -1.84533e-02, 3.26842e-02, -1.12445e-02, 1.22385e-03, -2.45747e-05, 1.23844e-08),
    10: (-1.60695, 1.1665e-01, -4.28065e-02, 7.4324e-03, -6.83192e-04, 5.58375e-05, -2.93506e-06, 0.0),
    11: (-1.0, 2.95461e-02, -1.49827e-02, 1.90029e-03, 1.1198e-05, -2.10342e-05, -1.78156e-06, 4.8249e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8379324B2/table-16")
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
