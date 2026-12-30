"""Zoom lens, 23 elements, 9.5 to 185.25 mm, f/2 to 2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 0.47  # no value depends on it

POSITIONS = {  # d7, d15, d18, d41
    1: (1.08, 53.75, 5.1, 8.894185),
    2: (36.03, 13.79, 10.11, 8.893445),
    3: (52.46, 6.32, 1.15, 8.867183),
}


def rows(d7, d15, d18, d41):
    """Surfaces 1 to 41: radius, thickness, index."""
    return [
        (622.723, 2.2, 1.76168),  # 1
        (77.855, 12.34, 1.48915),
        (-323.998, 7.78, None),
        (86.923, 8.56, 1.62032),
        (-1529.464, 0.15, None),  # 5
        (64.688, 6.06, 1.73234),
        (134.784, d7, None),
        (111.445, 0.8, 1.88814),
        (16.812, 4.65, None),
        (-47.842, 0.7, 1.82017),  # 10
        (33.779, 2.24, None),
        (28.944, 5.2, 1.81264),
        (-29.192, 0.54, None),
        (-24.664, 0.7, 1.79196),
        (132.572, d15, None),  # 15
        (-28.806, 0.75, 1.74679),
        (37.218, 3.81, 1.85501),
        (449.023, d18, None),
        (INF, 1.4, None),
        (-285.753, 4.45, 1.66152),  # 20
        (-27.952, 0.2, None),
        (64.233, 7.14, 1.48915),
        (-25.959, 1.2, 1.83932),
        (-72.322, 30.0, None),
        (47.982, 5.34, 1.48915),  # 25
        (-125.57, 2.5, None),
        (-96.426, 1.2, 1.69979),
        (191.57, 5.0, None),
        (-122.237, 1.2, 1.88815),
        (1090.682, 5.32, 1.48915),  # 30
        (-30.494, 0.15, None),
        (106.004, 1.2, 1.80642),
        (34.262, 2.67, None),
        (47.028, 8.44, 1.50349),
        (-20.185, 1.2, 1.88815),  # 35
        (-76.91, 2.56, None),
        (90.553, 4.83, 1.66152),
        (-49.369, 4.0, None),
        (INF, 30.0, 1.60718),
        (INF, 16.2, 1.51825),  # 40
        (INF, d41, None),  # 41
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6965481B2/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
