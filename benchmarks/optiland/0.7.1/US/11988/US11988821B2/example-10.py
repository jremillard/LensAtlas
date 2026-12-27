"""US11988821B2/example-10: zoom lens, 29 elements, 19.674 to 44.982 mm, f/2.75 to 2.76. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29

POSITIONS = {  # focal length, F-number, d17, d25, d28, d36
    1: (19.674, 2.75, 1.4, 26.861, 3.477, 20.269),
    2: (44.982, 2.76, 47.337, 1.394, 1.871, 1.405),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 8.6514649e-06, -9.668863e-09, 9.9704174e-12, -5.3661148e-15, -3.4563592e-20, 1.3516908e-21, 1.6604575e-25, -6.8237143e-28, 2.2118208e-31),
    3: (0.0, -6.5538024e-06, 7.9862477e-10, 4.1710477e-12, -1.1896135e-14, 7.1454562e-18, 7.9297546e-21, -5.7275142e-24, -1.1936475e-26, 1.0176655e-29),
    16: (0.0, -2.9194923e-07, -1.4686115e-11, -2.0616999e-13, 2.1952163e-16, 2.8438149e-20, -1.7223005e-22, 7.4982634e-26, -4.1240805e-29, 4.3107296e-32),
    30: (0.0, -1.0959113e-07, -1.0394234e-09, 7.4552103e-12, -1.696634e-14, -2.3184144e-17, 1.2779887e-19, 1.9189568e-22, -1.3800862e-24, 1.6108591e-27),
}  # fmt: skip


def rows(d17, d25, d28, d36):
    """Surfaces 1 to 53: radius, thickness, (index, Abbe number)."""
    return [
        (1568.22244, 2.401, (1.8061, 33.27)),  # 1
        (35.22811, 13.16, None),
        (56.67972, 1.801, (1.90366, 31.31)),
        (41.78951, 12.002, None),
        (-108.8589, 1.801, (1.804, 46.53)),  # 5
        (352.4782, 8.743, None),
        (114.21564, 5.387, (1.72825, 28.46)),
        (-522.34004, 2.071, None),
        (-779.27677, 6.033, (1.437, 95.1)),
        (-86.22576, 0.293, None),  # 10
        (196.56722, 1.802, (1.64769, 33.79)),
        (119.60212, 10.319, None),
        (73.57839, 1.802, (1.84666, 23.78)),
        (49.49185, 11.206, (1.437, 95.1)),
        (-377.22222, 0.837, None),  # 15
        (187.11289, 7.944, (1.6968, 55.53)),
        (-83.11907, d17, None),
        (120.65319, 1.101, (1.91082, 35.25)),
        (32.20267, 7.084, None),
        (457.70529, 1.021, (1.497, 81.61)),  # 20
        (31.06031, 4.976, (1.85896, 22.73)),
        (210.30396, 2.855, None),
        (-57.18409, 1.011, (1.86966, 20.02)),
        (-123.3762, 1.25, (1.883, 40.76)),
        (-205.11987, d25, None),  # 25
        (1112.81493, 4.312, (1.59551, 39.24)),
        (-45.22549, 1.051, (1.755, 52.32)),
        (380.19856, d28, None),
        (INF, 1.501, None),  # 29: stop
        (84.43825, 4.255, (1.801, 34.97)),  # 30
        (-135.32578, 0.121, None),
        (-624.42634, 2.0, (1.7552, 27.51)),
        (-209.46256, 1.762, None),
        (156.97368, 7.891, (1.53775, 74.7)),
        (-36.3098, 1.101, (1.79952, 42.24)),  # 35
        (1641.49902, d36, None),
        (62.65477, 5.83, (1.497, 81.61)),
        (-262.99569, 0.12, None),
        (296.64032, 4.728, (1.53172, 48.84)),
        (-74.51539, 0.12, None),  # 40
        (99.5984, 1.766, (1.8485, 43.79)),
        (42.30226, 4.905, (1.84666, 23.83)),
        (224.12745, 0.333, None),
        (50.64574, 8.458, (1.59522, 67.73)),
        (-40.92896, 1.139, (1.92119, 23.96)),  # 45
        (31.14555, 3.129, None),
        (118.80653, 8.069, (1.497, 81.61)),
        (-24.50827, 1.137, (1.90525, 35.04)),
        (-475.7142, 2.923, None),
        (120.59631, 6.942, (1.53172, 48.84)),  # 50
        (-47.29518, 2.0, None),
        (INF, 3.62, (1.51633, 64.14)),
        (INF, 39.664, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11988821B2/example-10")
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
