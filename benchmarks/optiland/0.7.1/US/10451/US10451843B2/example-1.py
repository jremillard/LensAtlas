"""Camera lens, 5 elements, 2.57 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.120864389, 0.044009793, 0.562780228, -1.991156117, 3.681797271, -4.040634724, 2.624085191, -0.930144336, 0.138274077),
    2: (0.0, -0.434871782, 0.830064593, 1.10017326, -15.27714427, 59.14639333, -124.0668707, 149.9094862, -98.03345939, 26.98551687),
    4: (-0.882221107, -0.39298463, 2.24895078, -18.87050401, 107.8844751, -385.6033369, 860.0948278, -1167.259025, 882.9519303, -285.8626377),
    5: (-3.121251873, -0.026628879, -1.627725892, 12.79091141, -62.36233713, 200.5888279, -420.202348, 546.1770783, -397.6090541, 123.3218402),
    6: (0.0, -0.006658106, -0.75063441, 3.548966939, -7.217543263, 1.832366772, 18.91866721, -34.85569703, 25.23825752, -6.768869494),
    8: (0.0, -0.043221787, -0.465350436, 1.734367196, -4.97992594, 13.08410323, -18.36279043, 12.23441959, -3.196718867, 0.0),
    9: (-6.18082836, -1.515481844, 7.667730336, -30.68849364, 84.63073419, -156.3603438, 189.889622, -143.3290289, 60.34770407, -10.78021256),
    10: (3.135656941, -0.532794435, 0.931193662, -1.264194021, 1.350340121, -1.034329435, 0.534950465, -0.176032477, 0.03313172, -0.002708752),
    11: (-5.926118676, -0.298181401, 0.44768731, -0.524126357, 0.42994465, -0.240852615, 0.089443712, -0.020949122, 0.002800061, -0.000163266),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.436, 1.5448),  # 1
    (5.188, 0.323, None),
    (INF, -0.13, None),
    (1.176, 0.57, 1.5448),
    (-3.29, 0.025, None),  # 5
    (3.954, 0.2, 1.63972),
    (1.462, 0.54, None),
    (-2.019, 0.558, 1.5448),
    (-0.571, 0.025, None),
    (4.521, 0.34, 1.5448),  # 10
    (0.58, 0.279, None),
    (INF, 0.32, 1.5168),
    (INF, 0.5309, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10451843B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
