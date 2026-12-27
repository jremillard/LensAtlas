"""US12669682B2/embodiment-5: camera lens, 7 elements, 12.45 mm, f/1.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 10000.0
STOP = 1
EPD = 12.45 / 1.93

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.482, None),  # 1: stop
    (3.9729, 2.135, (1.545, 56.1)),
    (-17.92, 0.099, None),
    (9.6922, 0.54, (1.566, 37.4)),
    (2.8201, 1.012, None),  # 5
    (14.62, 0.74, (1.562, 44.6)),
    (-159.6789, 0.005, (1.485, 53.2)),
    (-159.6789, 0.619, (1.669, 19.5)),
    (89.286, -0.165, None),
    (INF, 1.068, None),  # 10
    (-1.6748, 0.312, (1.587, 28.3)),
    (-2.2549, 0.093, None),
    (3.6268, 0.746, (1.639, 23.5)),
    (5.4136, 3.586, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 2.034, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    2: (-0.146972, 2.91992445e-04, -9.22038652e-05, 1.1855379e-05, -9.14978737e-07, 1.0296564e-07, -7.83326585e-08, 1.62953684e-08, -1.43455386e-09, 4.57132856e-11, 0.0, 0.0, 0.0),
    3: (-90.9003, 1.85561661e-04, 1.26663265e-03, -4.49570213e-04, 7.03970584e-05, -3.16520668e-06, -6.9175921e-07, 1.24480471e-07, -8.11010951e-09, 1.98588143e-10, 0.0, 0.0, 0.0),
    4: (7.07833, -2.53888619e-02, 8.18907284e-03, -1.2532362e-03, -3.5407111e-04, 2.94129967e-04, -1.00619949e-04, 2.21880814e-05, -3.40204547e-06, 3.62234729e-07, -2.55509306e-08, 1.07093961e-09, -2.01356199e-11),
    5: (-0.136784, -3.72761589e-02, 9.37113814e-03, -2.43176588e-03, 5.18071809e-04, -1.85315916e-04, 7.86541216e-05, -2.31704526e-05, 4.14990327e-06, -4.36286111e-07, 2.49250941e-08, -6.01316492e-10, 0.0),
    6: (-83.1241, -3.16550545e-03, -1.8028767e-03, 6.26810092e-04, 2.13880617e-04, -4.24944133e-04, 2.43487421e-04, -7.56321922e-05, 1.37168822e-05, -1.42529099e-06, 7.69732828e-08, -1.60718438e-09, 0.0),
    7: (99.0, -1.14675799e-02, 1.68434383e-03, -4.80259036e-03, 2.58810854e-03, -5.61836531e-04, 1.56902388e-05, 2.19064026e-06, 7.78949729e-06, -2.93775128e-06, 4.03522578e-07, -1.99782122e-08, 0.0),
    8: (99.0, -1.14675799e-02, 1.68434383e-03, -4.80259036e-03, 2.58810854e-03, -5.61836531e-04, 1.56902387e-05, 2.19064026e-06, 7.78949729e-06, -2.93775128e-06, 4.03522578e-07, -1.99782122e-08, 0.0),
    9: (17.6368, -7.80220058e-03, -4.09061418e-03, 4.06293543e-03, -3.60548552e-03, 2.12049681e-03, -7.57140763e-04, 1.57229595e-04, -1.53615462e-05, -3.31248377e-07, 2.11976519e-07, -1.36093612e-08, 0.0),
    11: (-1.0555, 9.1799312e-02, -1.12101076e-01, 1.09883333e-01, -8.194378e-02, 4.70109365e-02, -1.97502671e-02, 5.86270435e-03, -1.20160835e-03, 1.65013807e-04, -1.43719412e-05, 7.10569085e-07, -1.50570308e-08),
    12: (-1.11898, 3.07499922e-03, -6.17809849e-03, 2.14247609e-02, -2.52196437e-02, 1.90145222e-02, -9.28316799e-03, 3.00079855e-03, -6.52866689e-04, 9.49893696e-05, -8.8833733e-06, 4.83363288e-07, -1.16358591e-08),
    13: (-0.00948727, -9.96789607e-02, 6.5716183e-02, -4.06697428e-02, 1.9229591e-02, -6.61866359e-03, 1.62890115e-03, -2.83242842e-04, 3.41652797e-05, -2.76356921e-06, 1.40770024e-07, -3.98166163e-09, 4.54986355e-11),
    14: (0.629322, -3.72572512e-02, 6.72191934e-03, 8.90152434e-04, -1.96124042e-03, 1.08794626e-03, -3.5892757e-04, 7.81136873e-05, -1.14700016e-05, 1.12434524e-06, -7.04698557e-08, 2.55247076e-09, -4.06247527e-11),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 5: 8, 6: 11, 7: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12669682B2/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
