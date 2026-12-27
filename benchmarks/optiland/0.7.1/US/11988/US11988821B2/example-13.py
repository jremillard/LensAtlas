"""US11988821B2/example-13: zoom lens, 29 elements, 20.696 to 59.907 mm, f/2.75 to 2.76. Optiland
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

POSITIONS = {  # focal length, F-number, d19, d27, d30, d36
    1: (20.696, 2.75, 1.343, 3.262, 34.155, 21.851),
    2: (59.907, 2.76, 56.301, 1.463, 1.368, 1.479),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 6.2385404e-06, -8.4729553e-09, 1.7157211e-11, -2.9563262e-14, 3.8845521e-17, -3.5714076e-20, 2.1393224e-23, -7.4278742e-27, 1.1355785e-30),
    3: (0.0, -4.2498997e-06, 2.7953596e-09, -4.8702741e-12, -1.9879316e-15, 8.696082e-18, 3.243878e-21, -2.2817654e-23, 1.9989888e-26, -5.2422328e-30),
    11: (0.0, -1.2916591e-06, -2.7332774e-10, 2.9097833e-12, -9.366881e-15, 2.0337784e-17, -2.8718443e-20, 2.5100612e-23, -1.2338202e-26, 2.6097638e-30),
    51: (0.0, 8.3797972e-06, -3.9008076e-08, 7.2609102e-10, -7.8313114e-12, 5.2580025e-14, -2.2274484e-16, 5.773484e-19, -8.3450642e-22, 5.1440585e-25),
}  # fmt: skip


def rows(d19, d27, d30, d36):
    """Surfaces 1 to 53: radius, thickness, (index, Abbe number)."""
    return [
        (3361.49502, 2.5, (1.801, 34.97)),  # 1
        (42.59809, 9.135, None),
        (61.25402, 2.0, (1.90366, 31.31)),
        (39.35106, 16.006, None),
        (-71.83047, 1.25, (1.437, 95.1)),  # 5
        (733.9769, 5.402, None),
        (105.59128, 5.116, (1.84666, 23.78)),
        (-7423.25581, 3.581, None),
        (-115.077, 1.5, (1.5927, 35.31)),
        (-154.12994, 1.491, None),  # 10
        (100.31212, 8.227, (1.437, 95.1)),
        (-135.3084, 0.12, None),
        (2155.68153, 1.5, (1.58041, 39.96)),
        (273.06875, 7.672, None),
        (144.543, 1.5, (1.7888, 28.43)),  # 15
        (54.70175, 12.944, (1.437, 95.1)),
        (-135.01732, 0.12, None),
        (209.01469, 8.486, (1.6956, 59.05)),
        (-86.46085, d19, None),
        (105.77699, 1.19, (1.90882, 37.12)),  # 20
        (29.02955, 4.131, None),
        (931.19002, 1.15, (1.437, 95.1)),
        (27.84983, 4.509, (2.00069, 25.46)),
        (90.73626, 3.225, None),
        (-58.85634, 1.122, (1.89999, 20)),  # 25
        (-53.86251, 0.7, (1.9, 38)),
        (140.61327, d27, None),
        (192.70206, 4.259, (1.43001, 90.77)),
        (-56.67798, 1.14, (1.9, 20)),
        (-61.22245, d30, None),  # 30
        (INF, 1.001, None),  # 31: stop
        (56.94781, 4.434, (1.82156, 23.92)),
        (-742.21115, 0.12, None),
        (69.4357, 7.6, (1.50001, 55)),
        (-48.07892, 0.5, (1.89999, 36.11)),  # 35
        (136.79752, d36, None),
        (48.91757, 7.985, (1.57228, 68.84)),
        (-91.74811, 0.12, None),
        (42.96988, 1.2, (1.48399, 58)),
        (40.86406, 6.26, (1.52589, 50.15)),  # 40
        (-326.40378, 1.604, None),
        (157.05961, 6.654, (1.72974, 55.01)),
        (-33.27142, 1.08, (2.00069, 25.46)),
        (22.66202, 0.12, None),
        (22.94, 9.873, (1.437, 95.1)),  # 45
        (-34.76242, 1.0, (1.90366, 31.31)),
        (-227.46944, 2.335, None),
        (-41.60026, 1.13, (1.8765, 40.35)),
        (14285.02022, 0.12, None),
        (65.84945, 5.398, (1.9, 20)),  # 50
        (-65.21462, 2.0, None),
        (INF, 2.62, (1.5168, 64.2)),
        (INF, 35.304, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11988821B2/example-13")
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
