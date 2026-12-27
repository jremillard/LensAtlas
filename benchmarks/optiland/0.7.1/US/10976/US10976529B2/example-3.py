"""US10976529B2/example-3: zoom lens, 29 elements, 8.691 to 895.17 mm, f/1.77 to 4.64. Optiland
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
    1: (8.691, 1.77, 2.486, 296.118, 2.925, 1.957),
    2: (139.056, 1.77, 161.141, 85.742, 11.525, 45.079),
    3: (895.17, 4.64, 188.221, 3.978, 2.425, 108.862),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    11: (0.0, 4.7013404e-07, 5.3654744e-10, -5.6996907e-12, 3.2148542e-14, -9.855539e-17, 1.4343913e-19, -1.8432273e-23, -1.8806831e-25, 1.5139631e-28),
    22: (0.0, 1.4644574e-07, -4.1147033e-10, 1.1455076e-12, -1.7560718e-15, 1.6368068e-18, -9.2267764e-22, 2.9228018e-25, -4.1714278e-29, 7.8526941e-34),
    25: (0.0, -3.5951892e-07, -6.2145783e-10, 1.8373162e-12, -3.2651597e-15, 3.6738388e-18, -2.6519239e-21, 1.1923791e-24, -3.0432734e-28, 3.3691659e-32),
}  # fmt: skip


def rows(d10, d20, d22, d29):
    """Surfaces 1 to 57: radius, thickness, (index, Abbe number)."""
    return [
        (2485.87371, 4.4, (1.834, 37.16)),  # 1
        (344.8937, 2.26, None),
        (347.54017, 24.841, (1.43387, 95.18)),
        (-682.4544, 28.409, None),
        (346.10704, 19.757, (1.43387, 95.18)),  # 5
        (-1499.86797, 0.11, None),
        (233.99949, 18.656, (1.43387, 95.18)),
        (987.76179, 2.11, None),
        (199.61148, 13.55, (1.43875, 94.94)),
        (395.81043, d10, None),  # 10
        (65820.93248, 2.8, (1.90366, 31.31)),
        (81.25143, 3.623, None),
        (-340.73409, 1.7, (2.0509, 26.94)),
        (61.98534, 6.076, None),
        (-79.48445, 1.7, (1.8707, 40.73)),  # 15
        (69.5402, 4.771, (1.80809, 22.76)),
        (-484.87115, 0.12, None),
        (184.84837, 9.64, (1.80809, 22.76)),
        (-38.29774, 1.7, (1.816, 46.62)),
        (-1208.32686, d20, None),  # 20
        (221.00149, 9.912, (1.497, 81.54)),
        (-179.89604, d22, None),
        (90.0164, 14.386, (1.437, 95.1)),
        (-254.48396, 0.25, None),
        (218.37699, 4.044, (1.437, 95.1)),  # 25
        (1850.35004, 0.12, None),
        (211.52473, 2.0, (1.8, 29.84)),
        (72.92735, 15.203, (1.437, 95.1)),
        (-176.05182, d29, None),
        (INF, 5.752, None),  # 30: stop
        (-105.66905, 1.5, (1.7725, 49.6)),
        (84.1244, 0.12, None),
        (55.42337, 3.856, (1.80518, 25.46)),
        (225.91191, 1.753, None),
        (-203.28077, 1.5, (1.48749, 70.24)),  # 35
        (90.65293, 6.577, None),
        (-1014.88278, 1.8, (1.804, 46.58)),
        (61.22577, 4.748, (1.80518, 25.43)),
        (-194.217, 2.474, None),
        (-47.05438, 3.487, (1.883, 40.76)),  # 40
        (52.10547, 10.902, (1.54072, 47.23)),
        (-41.21095, 0.12, None),
        (193.44824, 12.659, (1.83481, 42.72)),
        (-425.64902, 8.271, None),
        (509.75125, 7.765, (1.72916, 54.68)),  # 45
        (-55.64499, 0.12, None),
        (4245.10436, 2.39, (1.95375, 32.32)),
        (39.54379, 1.674, None),
        (41.1188, 16.819, (1.56883, 56.36)),
        (-253.9253, 0.15, None),  # 50
        (61.79436, 6.631, (1.48749, 70.24)),
        (-53.53981, 1.8, (1.95375, 32.32)),
        (-118.07318, 0.25, None),
        (INF, 1.0, (1.51633, 64.14)),
        (INF, 33.0, (1.60863, 46.6)),  # 55
        (INF, 13.2, (1.51633, 64.14)),
        (INF, 17.318, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10976529B2/example-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
    # From surface 53, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[52:-1])
    )
print(json.dumps(out))
