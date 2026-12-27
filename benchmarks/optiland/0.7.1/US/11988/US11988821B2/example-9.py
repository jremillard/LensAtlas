"""US11988821B2/example-9: zoom lens, 29 elements, 19.677 to 49.985 mm, f/2.75 to 2.76. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 31

POSITIONS = {  # focal length, F-number, d17, d27, d30, d38
    1: (19.677, 2.75, 1.4, 23.223, 6.248, 20.014),
    2: (49.985, 2.76, 46.194, 1.407, 1.882, 1.402),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 8.5861252e-06, -9.7583854e-09, 1.0235954e-11, -5.5845927e-15, -3.9584773e-20, 1.4359616e-21, 1.6314332e-25, -7.1620035e-28, 2.3217356e-31),
    3: (0.0, -6.1755938e-06, 7.5290638e-10, 4.557037e-12, -1.3024286e-14, 6.8056432e-18, 9.0593115e-21, -4.4715872e-24, -1.2942142e-26, 9.5647004e-30),
    16: (0.0, -4.6453036e-07, -6.9710762e-11, 2.6617366e-14, 1.4972715e-17, -1.6344392e-19, 1.0370408e-22, 7.5037283e-26, 9.0107137e-29, -1.5638593e-31),
    18: (0.0, -2.7545836e-08, 1.011931e-09, -1.0244819e-11, 4.495412e-14, -7.7527308e-17, -7.4752695e-20, 5.6775785e-22, -1.1252817e-25, -1.9729098e-27),
}  # fmt: skip


def rows(d17, d27, d30, d38):
    """Surfaces 1 to 53: radius, thickness, (index, Abbe number)."""
    return [
        (4614.38562, 2.4, (1.8061, 33.27)),  # 1
        (36.01773, 11.512, None),
        (52.98224, 1.8, (1.90366, 31.31)),
        (40.32122, 13.405, None),
        (-96.46881, 1.899, (1.804, 46.53)),  # 5
        (609.20279, 4.402, None),
        (93.86674, 6.077, (1.72151, 29.23)),
        (4638.39363, 5.39, None),
        (-677.81998, 5.259, (1.437, 95.1)),
        (-90.85213, 0.613, None),  # 10
        (159.30386, 1.8, (1.64769, 33.79)),
        (118.68848, 10.319, None),
        (70.21529, 1.8, (1.80518, 25.42)),
        (47.67583, 12.159, (1.437, 95.1)),
        (-304.23268, 0.267, None),  # 15
        (133.22201, 8.189, (1.6968, 55.53)),
        (-92.08739, d17, None),
        (134.26182, 1.101, (1.90366, 31.31)),
        (29.92052, 4.585, None),
        (-617.79697, 0.9, (1.744, 44.79)),  # 20
        (370.17522, 0.197, None),
        (109.53184, 0.911, (1.497, 81.61)),
        (28.42809, 5.375, (1.85478, 24.8)),
        (302.38647, 2.515, None),
        (-56.50598, 1.21, (1.84666, 23.78)),  # 25
        (-77.64429, 1.001, (1.8485, 43.79)),
        (-512.66455, d27, None),
        (-1028.02721, 5.139, (1.57501, 41.5)),
        (-33.77153, 0.9, (1.6956, 59.05)),
        (369.36512, d30, None),  # 30
        (INF, 1.499, None),  # 31: stop
        (93.65417, 3.727, (1.834, 37.17)),
        (-197.16622, 0.119, None),
        (499.49887, 2.068, (1.72151, 29.23)),
        (-240.34411, 1.665, None),  # 35
        (155.77937, 8.009, (1.53775, 74.7)),
        (-36.14474, 0.9, (1.804, 46.53)),
        (-716.82253, d38, None),
        (57.01679, 8.099, (1.497, 81.61)),
        (-64.57883, 0.589, None),  # 40
        (100.13349, 1.034, (1.8485, 43.79)),
        (44.7528, 4.849, (1.84666, 23.83)),
        (498.84788, 0.2, None),
        (49.45453, 8.021, (1.59522, 67.73)),
        (-45.80312, 1.2, (1.92119, 23.96)),  # 45
        (31.58975, 2.836, None),
        (94.07172, 8.868, (1.497, 81.61)),
        (-23.3171, 0.901, (1.883, 40.76)),
        (-1030.5709, 2.952, None),
        (203.89375, 6.364, (1.56069, 58.34)),  # 50
        (-45.09836, 2.0, None),
        (INF, 3.62, (1.51633, 64.14)),
        (INF, 44.598, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11988821B2/example-9")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
