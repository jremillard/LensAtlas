"""US11294156B2/embodiment-4: zoom lens, 27 elements, 4.15 to 63.92 mm, f/1.86 to 2.97. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 36

POSITIONS = {  # focal length, F-number, d21, d30, d33, d35
    1: (4.15, 1.86, 0.64, 42.49, 15.87, 9.8),
    2: (16.33, 1.86, 39.5, 3.91, 19.96, 5.44),
    3: (63.92, 2.97, 55.37, 3.28, 2.1, 8.05),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (0.0, 8.53759e-06, 4.76599e-06, -2.91957e-07, 2.34876e-08, -1.09456e-09, 3.32114e-11, -1.52308e-12, 1.08361e-13, -5.29333e-15, 1.45131e-16, -1.88364e-18, 5.37314e-22, 2.49247e-22, -1.88075e-24),
    3: (0.0, -3.60251e-06, -2.13576e-06, 3.56225e-07, -5.67472e-08, 6.89385e-09, -5.37801e-10, 2.29023e-11, -1.96389e-13, -3.37819e-14, 1.85283e-15, -3.37814e-17, -3.01329e-19, 2.03629e-20, -2.20403e-22),
    10: (0.0, 4.29253e-09, 7.7413e-07, 4.39822e-08, 3.7297e-09, -1.74984e-09, 2.38598e-10, -1.60309e-11, 4.2943e-13, 8.2087e-15, -7.21051e-16, 1.99888e-18, 8.2873e-19, -2.3779e-20, 2.10538e-22),
    34: (-10.2237, 0.0, 8.99481e-07, 0.0, -2.52712e-09, 0.0, 6.95575e-13, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d21, d30, d33, d35):
    """Surfaces 1 to 52: radius, thickness, (index, Abbe number)."""
    return [
        (-2440.056, 2.5, (1.83481, 42.7)),  # 1
        (31.805, 17.32, None),
        (149.046, 2.0, (1.83481, 42.7)),
        (76.892, 10.51, None),
        (-106.503, 1.75, (1.8919, 37.1)),  # 5
        (-701.504, 0.15, None),
        (96.907, 4.26, (1.95906, 17.5)),
        (354.199, 2.0, None),
        (200.819, 7.84, (1.59522, 67.7)),
        (-102.442, 4.41, None),  # 10
        (-441.091, 8.07, (1.43387, 95.1)),
        (-54.784, 0.34, None),
        (-52.604, 1.7, (1.7552, 27.5)),
        (-112.274, 0.18, None),
        (172.755, 1.7, (1.9165, 31.6)),  # 15
        (56.67, 14.35, (1.43875, 94.7)),
        (-108.571, 0.4, None),
        (1049.793, 9.46, (1.43387, 95.1)),
        (-68.289, 0.4, None),
        (113.998, 8.57, (1.76385, 48.5)),  # 20
        (-173.194, d21, None),
        (86.514, 0.7, (2.001, 29.1)),
        (17.319, 4.15, None),
        (-67.204, 0.7, (1.43875, 94.7)),
        (58.617, 2.31, None),  # 25
        (-183.166, 5.73, (1.85478, 24.8)),
        (-14.517, 0.65, (1.883, 40.8)),
        (122.213, 0.21, None),
        (37.048, 2.97, (1.64769, 33.8)),
        (-233.512, d30, None),  # 30
        (-33.485, 0.75, (1.72916, 54.7)),
        (52.08, 2.45, (1.84666, 23.8)),
        (-2211.841, d33, None),
        (64.235, 6.57, (1.58913, 61.1)),
        (-54.423, d35, None),  # 35
        (INF, 2.07, None),  # 36: stop
        (146.474, 5.48, (1.51742, 52.4)),
        (-45.128, 1.0, (1.83481, 42.7)),
        (-186.32, 35.49, None),
        (54.214, 5.8, (1.6398, 34.5)),  # 40
        (-55.141, 1.5, None),
        (-110.898, 0.85, (1.883, 40.8)),
        (26.795, 5.81, (1.48749, 70.2)),
        (-120.522, 0.2, None),
        (77.533, 7.56, (1.43875, 94.7)),  # 45
        (-20.849, 0.85, (2.001, 29.1)),
        (-56.507, 0.13, None),
        (181.513, 5.35, (1.48749, 70.2)),
        (-30.62, 4.0, None),
        (INF, 33.0, (1.60859, 46.4)),  # 50
        (INF, 13.2, (1.5168, 64.2)),
        (INF, 7.45, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11294156B2/embodiment-4")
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
    # From surface 49, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[48:-1])
    )
print(json.dumps(out))
