"""US9261684B2/example-1: zoom lens, 28 elements, 8.55 to 940.19 mm, f/1.76 to 5.02. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 30

POSITIONS = {  # focal length, F-number, d10, d20, d22, d29
    1: (8.55, 1.76, 1.87, 298.66, 19.49, 3.05),
    2: (20.09, 1.76, 75.9, 194.76, 39.54, 12.87),
    3: (940.19, 5.02, 211.23, 4.52, 2.6, 104.72),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    11: (-10560674.0, -6.5099602e-07, 8.9671558e-07, -5.5248435e-08, -1.4133071e-09, 5.4439812e-10, -3.1254541e-11, 4.3046715e-13, 2.6343602e-15, 9.0135622e-16, -4.6125007e-17, 7.1632537e-19, -2.5129412e-20, 1.1132105e-21, -1.4831401e-23),
    21: (-3.5646895, -2.4140992e-07, -2.3544528e-08, 5.8498064e-09, -7.1343769e-10, 3.6959234e-11, -6.3445247e-13, -2.8840871e-15, -5.1813755e-16, 3.18018e-17, 2.1482522e-20, -2.121603e-20, 1.2922165e-22, 6.7146617e-24, -8.18236e-26),
    29: (-122.0203, 9.1703639e-07, -1.2356506e-08, 5.7433545e-08, -5.5744053e-09, 3.3706862e-10, -1.0113154e-11, 5.7897335e-14, 4.4708227e-15, -1.1548774e-16, 2.8521722e-18, -1.3847062e-19, 3.728166e-21, -4.3743445e-23, 1.7703554e-25),
}  # fmt: skip


def rows(d10, d20, d22, d29):
    """Surfaces 1 to 57: radius, thickness, (index, Abbe number)."""
    return [
        (-6658.4878, 4.4, (1.8061, 40.92)),  # 1
        (362.1042, 1.5, None),
        (356.0559, 25.98, (1.43387, 95.2)),
        (-556.303, 28.83, None),
        (390.8471, 18.53, (1.43387, 95.2)),  # 5
        (-1375.8077, 0.12, None),
        (258.612, 17.71, (1.43387, 95.2)),
        (1492.5823, 2.0, None),
        (211.4436, 12.51, (1.43875, 94.93)),
        (429.6666, d10, None),  # 10
        (17223.3108, 3.0, (2.001, 29.13)),
        (56.0298, 8.86, None),
        (-118.8746, 2.0, (1.816, 46.62)),
        (41.6839, 8.56, (1.80809, 22.76)),
        (-286.0359, 2.81, None),  # 15
        (-75.9789, 4.87, (1.80809, 22.76)),
        (-39.7367, 2.0, (1.7725, 49.6)),
        (345.609, 0.12, None),
        (167.0642, 2.0, (1.50155, 68.43)),
        (201.7166, d20, None),  # 20
        (174.1344, 9.5, (1.59522, 67.74)),
        (-272.456, d22, None),
        (105.7031, 13.47, (1.43875, 94.93)),
        (-261.2986, 3.0, (1.84666, 23.78)),
        (535.0155, 0.12, None),  # 25
        (134.9016, 15.02, (1.43387, 95.2)),
        (-121.8228, 0.12, None),
        (373.8429, 4.3, (1.43875, 94.93)),
        (-348.5653, d29, None),
        (INF, 6.94, None),  # 30: stop
        (-68.0334, 1.2, (1.53172, 48.84)),
        (37.4922, 0.12, None),
        (27.8976, 3.27, (1.80518, 25.42)),
        (32.6349, 7.75, None),
        (27.2839, 1.2, (1.61809, 60.54)),  # 35
        (23.0314, 7.22, None),
        (656.1219, 5.23, (1.80518, 25.42)),
        (-49.9872, 0.12, None),
        (-55.6831, 1.25, (1.804, 46.57)),
        (64.6932, 0.12, None),  # 40
        (38.4849, 15.3, (1.85533, 32.74)),
        (66.4774, 5.45, None),
        (-470.1445, 1.2, (1.88681, 33.58)),
        (113.0082, 0.5, None),
        (42.7815, 7.59, (1.47964, 82.12)),  # 45
        (-106.0172, 0.12, None),
        (89.7402, 1.2, (1.883, 40.76)),
        (27.3135, 11.46, (1.497, 81.54)),
        (-71.4908, 0.22, None),
        (INF, 1.0, (1.51633, 64.14)),  # 50
        (INF, 0.2, None),
        (47.5524, 8.41, (1.48749, 70.23)),
        (-57.7686, 1.2, (1.83481, 42.71)),
        (-101.659, 0.0, None),
        (INF, 33.0, (1.60863, 46.6)),  # 55
        (INF, 13.2, (1.51633, 64.14)),
        (INF, 18.17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9261684B2/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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
            is_stop=i == STOP,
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


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 54, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[53:-1])
    )
print(json.dumps(out))
