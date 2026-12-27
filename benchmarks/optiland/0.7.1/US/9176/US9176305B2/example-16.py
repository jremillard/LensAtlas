"""US9176305B2/example-16: camera lens, 6 elements, 5.11 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 5.11 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-21.0102, 1.75, (1.58913, 61.1)),  # 1
    (4.904, 1.2501, None),
    (6.9855, 2.5, (1.883, 40.8)),
    (-10.526, 1.1001, None),
    (-5.4099, 0.8, (1.61396, 25.5)),  # 5
    (8.1243, 0.25, None),
    (INF, 0.25, None),  # 7: stop
    (72.2471, 2.95, (1.62041, 60.3)),
    (-4.6069, 0.15, None),
    (5.3928, 2.8506, (1.53389, 56)),  # 10
    (-12.401, 1.0, None),
    (-8.0297, 0.7, (1.92286, 18.9)),
    (-35.0, 1.5, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 1.3056, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    5: (-1.0, 1.2588476e-02, -5.9309926e-02, 7.8712342e-02, -5.7590302e-02, 2.1358796e-02, -3.1128204e-03),
    6: (-1.0, -2.6965044e-03, -6.624122e-03, 2.8755124e-03, 1.4787029e-03, -1.4086614e-03, 3.5269203e-04),
    10: (-1.0, -7.4948547e-04, 8.2458115e-04, -7.9531934e-04, 6.0536347e-04, -2.1019359e-04, 3.38369e-05),
    11: (-1.0, 3.8701776e-03, -5.1881882e-03, 3.7066104e-03, -1.7491324e-03, 4.1797856e-04, -2.8406092e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9176305B2/example-16")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
