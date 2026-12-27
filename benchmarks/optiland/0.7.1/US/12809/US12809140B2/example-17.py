"""US12809140B2/example-17: zoom lens, 17 elements, 17.55 to 275.57 mm, f/3.51 to 6.29. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d5, d13, d21, d23, d32
    1: (17.55, 3.51, 0.6924, 36.0904, 1.8763, 10.3798, 27.0404),
    2: (59.68, 4.9, 26.9191, 13.8642, 2.1213, 4.638, 58.5257),
    3: (275.57, 6.29, 66.8226, 0.6973, 2.0356, 1.1904, 88.4096),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    22: (-5.2415742, 0.0, -4.8709802e-06, 0.0, 1.4921187e-08, 0.0, 5.6742705e-10, 0.0, 3.0631696e-13, 0.0, -2.0430458e-14, 0.0, 0.0, 0.0, 0.0),
    23: (-3.5354273, 0.0, 1.6663465e-05, 0.0, -6.3561018e-08, 0.0, 6.4983613e-10, 0.0, 2.8711255e-12, 0.0, -3.4113154e-14, 0.0, 0.0, 0.0, 0.0),
    24: (-2.1255368, 0.0, 3.8590405e-06, 0.0, 8.0538629e-08, 0.0, -1.0722884e-09, 0.0, 8.0978404e-12, 0.0, 1.4330851e-15, 0.0, 0.0, 0.0, 0.0),
    25: (0.3907713, 0.0, 2.5482827e-05, 0.0, 3.82639e-08, 0.0, -1.0104811e-09, 0.0, 8.821075e-12, 0.0, -1.2860851e-15, 0.0, 0.0, 0.0, 0.0),
    31: (-0.15129349, 1.4872458e-20, 3.1177033e-04, 3.6539332e-07, -4.1637627e-06, 2.6869062e-08, 3.7824448e-08, -3.6214814e-10, -2.1806265e-10, 1.7947265e-12, 7.5194685e-13, -4.0346138e-15, -1.4014481e-15, 3.4456621e-18, 1.0802811e-18),
    32: (3.9999996, 0.0, 3.0937167e-04, 5.6898227e-07, -4.0337745e-06, 3.3886338e-08, 3.5046078e-08, -4.2625201e-10, -1.929053e-10, 2.0575181e-12, 6.3985141e-13, -4.5660065e-15, -1.1570675e-15, 3.8720967e-18, 8.7149147e-19),
}  # fmt: skip


def rows(d5, d13, d21, d23, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (156.029, 1.4739, (1.97373, 31.29)),  # 1
        (79.7152, 6.5935, (1.52359, 77.56)),
        (-318.522, 0.0998, None),
        (79.4803, 4.6846, (1.60063, 65.74)),
        (688.7552, d5, None),  # 5
        (-571.6433, 0.8764, (1.80707, 48.34)),
        (25.3348, 4.5656, None),
        (-94.0722, 0.7309, (1.73317, 55.9)),
        (32.9871, 0.0998, None),
        (31.5825, 2.8196, (1.95117, 17.44)),  # 10
        (100.9861, 1.9398, None),
        (-57.1222, 0.7, (1.50047, 81.08)),
        (267.813, d13, None),
        (31.4193, 3.5081, (1.67765, 33.55)),
        (-72.4326, 1.5, None),  # 15
        (INF, 1.5, None),  # 16: stop
        (30.1001, 4.2751, (1.44235, 89.06)),
        (-28.1752, 0.6412, (1.99999, 26.37)),
        (75.9564, 0.1002, None),
        (26.5267, 3.8526, (1.48613, 83.26)),  # 20
        (-53.2562, d21, None),
        (-27.0529, 0.6391, (1.45783, 87.57)),
        (29.1682, d23, None),
        (22.2635, 4.8559, (1.71234, 57.1)),
        (-36.8329, 0.0998, None),  # 25
        (269.5773, 0.6625, (1.82638, 23.68)),
        (22.742, 1.182, None),
        (44.3352, 5.8643, (1.83255, 24.64)),
        (-16.6882, 0.6593, (1.92169, 32.09)),
        (-304.5946, 1.1959, None),  # 30
        (-42.9014, 0.8113, (1.43599, 67.48)),
        (-946.6194, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12809140B2/example-17")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
