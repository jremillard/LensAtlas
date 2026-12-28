"""US12372746B2/embodiment-10: wide-angle lens, 5 elements, 3.09 mm, f/2.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.09 / 2.38
HALF_FIELD = 56.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.048, None),  # 1: stop
    (2.9042, 0.287, (1.639, 55.4)),
    (7.4567, 0.179, None),
    (-116.4338, 0.612, (1.544, 56)),
    (-2.6795, 0.47, None),  # 5
    (-1.245, 0.2, (1.669, 19.5)),
    (-1.7787, -0.22, None),
    (INF, 0.331, None),
    (-9.0971, 0.536, (1.562, 44.6)),
    (-17.3553, 0.223, None),  # 10
    (1.0349, 0.9, (1.566, 37.4)),
    (0.9551, 0.73, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.178, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (-0.88391, -5.70452178e-02, -6.66351394e-02, 4.30075767e-03, -8.92809817e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-84.4913, -7.07895209e-02, -1.04630908e-01, -6.03818613e-02, 9.80507286e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (90.0, -7.1279852e-02, -1.18378449e-01, 1.27813202e-02, -1.18361304e-01, 1.07821668e-02, -1.07959966e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (3.34036, -4.69036627e-02, -1.47209126e-01, 4.18036983e-01, -1.07277391e+00, 1.37747412e+00, -9.31889559e-01, 2.45430047e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-0.914613, -4.64225266e-01, 2.83188709e+00, -1.38366445e+01, 4.11865277e+01, -7.95127556e+01, 1.03273824e+02, -8.99163331e+01, 5.03376556e+01, -1.63265688e+01, 2.32127951e+00, 0.0, 0.0, 0.0, 0.0),
    7: (-2.74879, 3.33079141e-02, 4.65243017e-01, -3.72212928e+00, 9.0464187e+00, -1.1807777e+01, 9.3696257e+00, -4.545142e+00, 1.24516637e+00, -1.47786292e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (26.4821, 6.61426053e-01, -1.28452933e+00, 1.75019399e+00, -1.80467748e+00, 1.27998255e+00, -5.29749181e-01, 5.6802831e-02, 5.81173189e-02, -3.13956815e-02, 6.59955583e-03, -5.28397399e-04, 0.0, 0.0, 0.0),
    10: (70.5201, -2.94528186e-01, 8.37432451e-01, -7.20399444e-01, -1.88676111e-01, 9.05323956e-01, -8.87404817e-01, 4.91193125e-01, -1.74367659e-01, 4.0566862e-02, -6.0006192e-03, 5.12858268e-04, -1.93007737e-05, 0.0, 0.0),
    11: (-4.73426, -2.04309746e-01, 1.25703643e-01, 2.67442827e-02, -1.23442026e-01, 9.52833952e-02, -3.86671236e-02, 9.76738654e-03, -1.62756557e-03, 1.80941361e-04, -1.30454923e-05, 5.56953149e-07, -1.07762366e-08, 0.0, 0.0),
    12: (-1.88081, -2.74820252e-01, 2.45229447e-01, -1.49169165e-01, 6.23465639e-02, -1.84143173e-02, 3.93159751e-03, -6.1481153e-04, 7.07115895e-05, -5.95343925e-06, 3.61367758e-07, -1.53424989e-08, 4.3082677e-10, -7.16023647e-12, 5.3074233e-14),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12372746B2/embodiment-10")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
