"""Zoom lens, 21 elements, 9.5 to 185.25 mm, f/2 to 2.85. Optiland 0.7.1.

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
    1: (1.08, 53.75, 5.1, 8.713413),
    2: (36.03, 13.79, 10.11, 8.712676),
    3: (52.46, 6.32, 1.15, 8.686527),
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
        (-1109.872, 4.46, 1.6734),  # 20
        (-30.372, 0.2, None),
        (104.731, 6.31, 1.48915),
        (-26.574, 1.2, 1.83932),
        (-74.569, 30.0, None),
        (170.165, 3.69, 1.48915),  # 25
        (-86.018, 2.5, None),
        (46.559, 4.04, 1.69979),
        (178.87, 5.0, None),
        (-66.299, 1.2, 1.88815),
        (151.817, 7.03, 1.48915),  # 30
        (-37.731, 0.15, None),
        (74.679, 1.2, 1.80642),
        (28.773, 4.28, None),
        (78.908, 8.64, 1.52033),
        (-20.059, 1.2, 1.88615),  # 35
        (-66.519, 4.03, None),
        (1248.781, 4.71, 1.66152),
        (-35.175, 4.0, None),
        (INF, 30.0, 1.60718),
        (INF, 16.2, 1.51825),  # 40
        (INF, d41, None),  # 41
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6965481B2/embodiment-2")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
