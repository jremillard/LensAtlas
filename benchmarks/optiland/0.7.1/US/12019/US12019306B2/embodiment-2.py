"""US12019306B2/embodiment-2: wide-angle lens, 6 elements, 1.78 mm, f/2.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.78 / 2.26

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.3787, 0.332, (1.545, 56.1)),  # 1
    (2.3122, 0.667, None),
    (1.8347, 0.427, (1.686, 18.4)),
    (2.4511, 0.238, None),
    (INF, -0.048, None),  # 5: stop
    (2.2767, 0.599, (1.544, 56)),
    (-2.1501, -0.084, None),
    (INF, 0.306, None),
    (-4.0017, 0.24, (1.686, 18.4)),
    (8.6779, 0.2, None),  # 10
    (4.2311, 0.942, (1.544, 56)),
    (-1.0826, 0.03, None),
    (1.1257, 0.35, (1.587, 28.3)),
    (0.5984, 0.677, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.381, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    1: (-0.365593, 3.9991561e-01, -4.9205536e-01, 4.9395687e-01, -3.6395896e-01, 1.8891968e-01, -6.6633262e-02, 1.5131525e-02, -1.9938726e-03, 1.1580744e-04, 0.0, 0.0),
    2: (0.468434, 4.1220279e-01, 2.6706091e-01, -3.2144036e+00, 1.002427e+01, -1.7675379e+01, 1.9117385e+01, -1.2483601e+01, 4.481465e+00, -6.7601012e-01, 0.0, 0.0),
    3: (-0.00238606, -4.0602998e-02, -2.1087501e-01, 4.2414755e-01, -7.5793262e-01, 7.7536837e-01, -3.1866466e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (2.2531, -3.6976737e-02, 5.8437391e-02, -4.8070774e-01, 1.6101368e+00, -1.3116573e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.616463, 3.5280255e-02, -2.7980564e-01, 9.0799477e-01, -2.121423e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-0.685307, -2.6250287e-01, 3.4497091e-01, -3.5772373e+00, 1.9595586e+01, -7.3101708e+01, 1.5491697e+02, -1.7135847e+02, 7.4330784e+01, 0.0, 0.0, 0.0),
    9: (0.0, -6.7308846e-01, 5.0777633e-01, 1.1080036e+00, -1.1621449e+01, 4.2340901e+01, -8.6177547e+01, 9.0384008e+01, -3.6801127e+01, 0.0, 0.0, 0.0),
    10: (0.0, -5.2230843e-01, 4.4897488e-01, 6.1109098e-01, -3.2361538e+00, 6.8535939e+00, -7.9877675e+00, 5.003772e+00, -1.3101593e+00, 0.0, 0.0, 0.0),
    11: (0.0, 7.7850872e-02, -6.845062e-01, 1.9737474e+00, -3.4903197e+00, 4.1548398e+00, -3.4121515e+00, 1.9302492e+00, -7.357577e-01, 1.7971258e-01, -2.5302516e-02, 1.5566255e-03),
    12: (-1.0, 2.8764936e-01, -2.847351e-01, 9.974899e-02, 4.0816753e-01, -7.3391598e-01, 5.9666148e-01, -2.8244503e-01, 8.2041763e-02, -1.4375718e-02, 1.3887836e-03, -5.6353858e-05),
    13: (-1.0, -6.5461268e-01, 4.7184607e-01, -1.8674406e-01, -6.3750031e-02, 1.870311e-01, -1.6595775e-01, 8.3382402e-02, -2.537702e-02, 4.6227913e-03, -4.6432291e-04, 1.9803117e-05),
    14: (-3.0902, -3.4278309e-01, 3.6705489e-01, -3.0361601e-01, 1.8595435e-01, -8.1428446e-02, 2.48313e-02, -5.1717407e-03, 7.1576415e-04, -6.252856e-05, 3.0986431e-06, -6.5817603e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12019306B2/embodiment-2")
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
