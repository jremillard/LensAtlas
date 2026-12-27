"""US12571987B2/embodiment-2: camera lens, 4 elements, 18.003 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 18.003 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.428, 1.2, (1.537, 55.7)),  # 1: stop
    (-23.359, 0.3, None),
    (-13.891, 0.8, (1.57, 37.4)),
    (-14.166, 0.3, None),
    (-15.3029, 0.8, (1.57, 37.4)),  # 5
    (-41.1437, 0.177, None),
    (-32.728, 0.545, (1.619, 25.9)),
    (15.6308, 1.0, None),
    (INF, 2.5, (1.518, 64.2)),
    (INF, 11.5, (1.518, 64.2)),  # 10
    (INF, 3.0, (1.518, 64.2)),
    (INF, 0.3, None),
    (INF, 0.21, (1.518, 64.2)),
    (INF, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6
    1: (-0.427289636, 1.35352e-04, -3.6135e-05),
    2: (-10.96366395, 7.23892e-05, 8.20897e-05),
    3: (-6.51352873, 5.29063e-04, 1.6957e-04),
    4: (-37.04127429, -8.64e-06, 3.03313e-04),
    5: (-10.76862408, 3.678668e-03, 3.38754e-04),
    6: (-98.79646204, 1.369146e-03, 5.35777e-04),
    7: (-94.95677185, 1.178011e-03, 2.20387e-04),
    8: (-12.94419926, 4.860345e-03, -1.42782e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12571987B2/embodiment-2")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
