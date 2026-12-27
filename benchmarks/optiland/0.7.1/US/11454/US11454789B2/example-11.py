"""US11454789B2/example-11: zoom lens, 16 elements, 18.56 to 193.89 mm, f/3.61 to 6.51. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d22, d25, d29
    1: (18.56, 3.61, 0.8, 24.6858, 1.5199, 13.0415, 9.2906),
    2: (52.66, 4.94, 26.8047, 9.4103, 4.4013, 10.1601, 24.7015),
    3: (193.89, 6.51, 59.2248, 1.5524, 1.5547, 13.0067, 44.0436),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (0.0, 4.0460023e-21, -1.4114206e-05, -1.0219271e-06, 5.074525e-08, 7.6888853e-09, -7.6710182e-10, -2.1313414e-12, 1.1078286e-12),
    7: (0.0, -1.2548636e-20, -1.7165653e-06, -3.1779854e-06, 2.3857269e-07, 9.2602597e-09, -1.9818685e-09, -5.0902477e-11, 6.4888469e-12),
    11: (0.0, 8.6736174e-20, 1.1894439e-04, -1.7582637e-05, -5.946791e-07, 3.4687344e-07, -1.1164209e-08, -1.8066767e-09, 1.0078962e-10),
    12: (0.0, 0.0, 7.2628903e-05, -1.5615298e-05, -7.266812e-07, 3.0740543e-07, -7.1690861e-09, -1.8487776e-09, 8.4762987e-11),
    14: (0.0, 0.0, -2.7236992e-05, 5.7102393e-06, -9.2625984e-07, -1.8838005e-09, 1.3846061e-08, -4.8280516e-10, -1.3151255e-10),
    15: (0.0, 2.1684043e-20, 3.0445147e-05, 3.582004e-06, -1.4268244e-07, -1.2516016e-08, 7.0096759e-09, -3.7852546e-10, -8.3963915e-11),
    21: (0.0, 1.3877788e-18, -3.7054707e-05, -2.284101e-05, 1.0073075e-05, -2.5095814e-06, 3.7341999e-07, -3.1630727e-08, 1.0939354e-09),
    22: (0.0, -1.3877788e-18, 4.4527487e-05, -1.7819648e-05, 6.9839189e-06, -1.7087197e-06, 2.5827328e-07, -2.2516527e-08, 7.9591119e-10),
}  # fmt: skip


def rows(d5, d12, d22, d25, d29):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (75.70299, 1.7, (1.69895, 30.13)),  # 1
        (50.90555, 7.51, (1.437, 95.1)),
        (639.17995, 0.15, None),
        (68.88187, 4.508, (1.59282, 68.62)),
        (283.59615, d5, None),  # 5
        (34.37981, 1.6, (1.854, 40.38)),
        (10.98901, 6.609, None),
        (-71.51416, 0.7, (1.83481, 42.72)),
        (51.28111, 4.952, (1.80809, 22.76)),
        (-21.7211, 0.515, None),  # 10
        (-17.54932, 0.7, (1.854, 40.38)),
        (-84.77184, d12, None),
        (INF, 0.8, None),  # 13: stop
        (17.13518, 4.394, (1.58313, 59.38)),
        (-99.99813, 0.687, None),  # 15
        (33.74503, 4.765, (1.48749, 70.24)),
        (-16.4933, 0.15, None),
        (-24.8843, 0.6, (1.762, 40.1)),
        (11.96991, 3.01, (1.497, 81.54)),
        (23.07931, 2.0, None),  # 20
        (16.49756, 5.049, (1.4971, 81.56)),
        (-21.73039, d22, None),
        (154.06781, 2.0, (1.85026, 32.27)),
        (-46.69333, 0.61, (1.618, 63.33)),
        (15.1918, d25, None),  # 25
        (-37.57823, 1.0, (1.65412, 39.68)),
        (-257.27931, 0.15, None),
        (29.75306, 3.304, (1.53996, 59.46)),
        (121.62625, d29, None),
        (INF, 0.6, (1.54763, 54.99)),  # 30
        (INF, 0.81, None),
        (INF, 0.35, (1.54763, 54.99)),
        (INF, 0.6, (1.54763, 54.99)),
        (INF, 0.6, (1.54763, 54.99)),
        (INF, 0.5, None),  # 35
        (INF, 0.7, (1.49784, 54.95)),
        (INF, 1.1, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11454789B2/example-11")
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
    # From surface 29, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[28:-1])
    )
print(json.dumps(out))
