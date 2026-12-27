"""US8780460B2/embodiment-9: miniature camera lens, 5 elements, 1.94 mm, f/2.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.94 / 2.52

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.23, 0.302, (1.542, 62.9)),  # 1
    (2.076, 0.045, None),
    (INF, 0.026, None),  # 3: stop
    (0.897, 0.173, (1.634, 23.8)),
    (0.86, 0.163, None),  # 5
    (11.662, 0.526, (1.544, 55.9)),
    (-0.96, 0.07, None),
    (-0.939, 0.318, (1.634, 23.8)),
    (-0.99, 0.035, None),
    (1.327, 0.398, (1.583, 30.2)),  # 10
    (0.595, 0.35, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.196, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (1.0678, 6.2604e-04, 9.4298e-01, -2.0235e+00, 2.9709e+00, 2.0347e+01, -4.9175e+01, 0.0),
    2: (-74.304, -4.2117e-01, 4.0818e+00, -1.2289e+01, 1.7887e+01, -2.8924e+01, -1.1655e+02, 0.0),
    4: (-9.4874, -1.0225e+00, -6.7967e-01, -2.4085e+00, 1.7222e+01, -7.4353e+01, -8.4479e+02, 0.0),
    5: (-5.883, -5.1463e-01, -2.4729e+00, 6.75e+00, -5.586e+00, -8.1947e+01, 5.275e+01, 0.0),
    6: (45.701, -1.6576e-01, 4.5943e-02, 6.2559e-01, -1.2737e+01, 1.0958e+01, 6.7437e+01, -1.9271e+02),
    7: (-0.41176, -5.0266e-01, 1.8585e-01, 1.5128e+00, -8.9977e+00, 2.9263e+00, 1.5268e+01, 0.0),
    8: (-6.1304, -2.6646e-02, -9.9251e-01, 4.5818e+00, -2.1954e+01, 3.6835e+01, -2.7561e+01, -1.281e+01),
    9: (-2.8829, 2.9081e-01, 1.4717e+00, -5.3926e+00, 8.9578e+00, -8.2153e+00, 3.7951e+00, -6.1405e-01),
    10: (-1.53582, -1.82932e+00, 4.39222e+00, -7.89378e+00, 1.05597e+01, -8.94799e+00, 4.1545e+00, -8.04498e-01),
    11: (-4.6881, -7.1901e-01, 1.3393e+00, -1.9902e+00, 1.9983e+00, -1.3039e+00, 4.9107e-01, -7.8937e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8780460B2/embodiment-9")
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
