"""US12560782B2/embodiment-4: wide-angle lens, 7 elements, 4.461 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 4.461 / 1.8
HALF_FIELD = 50.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.3708, 0.6, (1.777, 49.6)),  # 1
    (4.5113, 5.114, None),
    (-3.5483, 1.6447, (1.877, 31.1)),
    (-7.1741, 0.2664, None),
    (6.9348, 2.0886, (1.713, 27.7)),  # 5
    (-30.01, 0.6818, None),
    (-19.4052, 0.8931, (1.542, 69)),
    (-10.7718, 0.0, None),
    (INF, 0.3, None),  # 9: stop
    (8.5417, 3.1464, (1.607, 58)),  # 10
    (-4.2751, 0.6, (1.749, 25.7)),
    (7.7675, 0.1006, None),
    (10.2983, 1.4257, (1.735, 47.1)),
    (-10.5262, 2.7218, None),
    (INF, 0.4, (1.519, 64.2)),  # 15
    (INF, 0.55, None),
    (INF, 0.4, (1.519, 64.2)),
    (INF, 3.5669, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.41513, 2.91518e-03, -1.23618e-04, 1.81365e-06, -5.62274e-08),
    4: (-2.61666, 2.47729e-03, -2.08587e-05, -1.19453e-06, 0.0),
    5: (-0.277108, -6.87241e-05, 2.69573e-05, -3.27656e-07, 0.0),
    6: (-53.7751, -1.06289e-04, 5.39755e-05, -8.91816e-07, 0.0),
    13: (0.0, 4.31147e-04, 2.95271e-05, 1.79876e-07, 0.0),
    14: (0.0, 1.10599e-03, 3.56385e-05, 1.74588e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 11, 7: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12560782B2/embodiment-4")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
# From surface 14, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[13:-1])
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
