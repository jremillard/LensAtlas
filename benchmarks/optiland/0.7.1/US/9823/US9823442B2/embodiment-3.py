"""US9823442B2/embodiment-3: miniature camera lens, 5 elements, 4.213 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.213 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.145, None),  # 1: stop
    (3.534657686, 0.471, (1.565, 58)),
    (7.81236918, 0.586, None),
    (2.822626224, 0.325, (1.65, 21.4)),
    (1.985209545, 0.264, None),  # 5
    (11.75336936, 1.196, (1.565, 58)),
    (-3.253909835, 0.293, None),
    (-2.22284353, 1.575, (1.565, 58)),
    (-1.563798275, 0.05, None),
    (1.558231198, 0.594, (1.65, 21.4)),  # 10
    (0.986694788, 1.1, None),
    (INF, 0.2, (1.517, 64.13)),
    (INF, 0.868, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.977068, 1.098633e-02, 2.319785e-03, 2.996871e-03, -3.691859e-03, 2.091936e-03, -4.122099e-04),
    3: (21.1485, -1.238072e-02, 6.300502e-03, -9.72252e-04, -2.700887e-03, 2.191996e-03, -5.913398e-04),
    4: (-3.624664, -7.985815e-02, 9.603717e-03, -2.768694e-03, -4.948109e-03, 4.524405e-03, -1.269242e-03),
    5: (-4.92665, -2.609518e-02, -2.311708e-03, 6.602582e-04, 1.199751e-03, -6.93658e-04, 9.191768e-05),
    6: (21.58932, -1.403401e-02, 7.68582e-03, -1.263843e-03, -5.047905e-04, 1.346364e-04, -2.169741e-05),
    7: (-2.922467, -2.769946e-02, 4.277374e-03, 6.948186e-04, -5.303332e-05, 7.805994e-05, -2.072787e-05),
    8: (-7.275649, -4.962423e-02, 1.200437e-02, -8.291755e-04, -4.18342e-06, 6.047232e-05, -1.170713e-05),
    9: (-3.083961, -2.602788e-02, 2.079945e-03, -1.029695e-04, -2.753477e-05, 1.983467e-06, 7.009877e-08),
    10: (-2.369355, -3.222428e-02, 2.328226e-03, -2.902555e-04, 1.919158e-05, 1.336788e-06, -3.167806e-07),
    11: (-2.49825, -2.329897e-02, 1.677384e-03, -6.996538e-05, -2.886734e-06, 2.320962e-07, -4.89097e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9823442B2/embodiment-3")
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
