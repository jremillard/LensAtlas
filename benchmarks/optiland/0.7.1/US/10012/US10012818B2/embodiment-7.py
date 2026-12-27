"""US10012818B2/embodiment-7: miniature camera lens, 7 elements, 8.038 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 8.038 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.370533686, 0.857, (1.544, 55.96)),  # 1
    (29.30301143, 0.1, None),
    (INF, 0.1, None),  # 3: stop
    (3.12711192, 0.4, (1.642, 22.46)),
    (2.882883972, 0.493, None),  # 5
    (15.14285532, 0.939, (1.544, 55.96)),
    (265.8504245, 0.521, None),
    (24.52918758, 1.246, (1.544, 55.96)),
    (-8.604173404, 0.742, None),
    (-2.082946571, 1.34, (1.642, 22.46)),  # 10
    (-2.611584621, 0.1, None),
    (3.689563813, 1.162, (1.544, 55.96)),
    (17.83563434, 0.386, None),
    (-8.374156765, 0.809, (1.642, 22.46)),
    (8.179068501, 0.775, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 2.1, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.162668, 9.806269e-04, 2.852215e-05, -2.793618e-04, 9.7115e-05, -1.699039e-05, 1.477033e-06, -5.436591e-08),
    2: (-37.40616, -1.00261e-02, 3.148132e-03, -1.2381e-03, 3.452877e-04, -5.869102e-05, 5.274373e-06, -1.947209e-07),
    4: (-4.467216, -5.819424e-03, -1.280554e-03, -1.206051e-03, 7.002432e-04, -1.571054e-04, 1.681269e-05, -7.061961e-07),
    5: (-0.8816515, -1.044292e-02, -3.262546e-03, 3.564025e-04, 1.565349e-04, -5.506379e-05, 6.010363e-06, -1.866632e-07),
    6: (31.22621, -3.013959e-03, 9.093095e-04, -2.937216e-04, 4.492416e-05, -1.152735e-05, 1.039317e-06, -2.098868e-08),
    7: (89.80644, -1.196199e-02, -1.585004e-05, 6.150047e-04, -2.852795e-04, 6.181411e-05, -6.74671e-06, 2.792579e-07),
    8: (73.45239, -1.223081e-02, -2.110605e-03, 1.058762e-03, -4.252694e-04, 8.892247e-05, -9.999894e-06, 4.736099e-07),
    9: (-13.79081, -7.79697e-03, -1.132452e-03, 1.228728e-04, -5.744935e-05, 1.395145e-05, -1.251491e-06, 3.780413e-08),
    10: (-0.581103, 2.74602e-02, -7.456404e-03, 2.072518e-03, -4.045295e-04, 5.849647e-05, -4.737231e-06, 1.571011e-07),
    11: (-0.5749937, 6.760562e-03, -1.488546e-04, -2.507601e-05, 2.56355e-05, -3.729998e-06, 2.389337e-07, -5.7526e-09),
    12: (-7.422283, 1.199539e-03, -9.121168e-04, 2.009982e-04, -2.842517e-05, 1.891337e-06, -5.732304e-08, 6.4969e-10),
    13: (-89.16099, -6.349839e-03, 3.428679e-03, -5.635489e-04, 4.279988e-05, -1.739114e-06, 3.695775e-08, -3.2469e-10),
    14: (1.392033, 1.031058e-02, 4.971507e-05, -1.878518e-04, 2.330437e-05, -1.313597e-06, 3.648558e-08, -4.0581e-10),
    15: (-24.40387, 9.061332e-03, -1.815579e-03, 1.656092e-04, -8.398939e-06, 2.408463e-07, -3.66144e-09, 2.29e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10012818B2/embodiment-7")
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
