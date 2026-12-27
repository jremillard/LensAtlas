"""US12517336B2/embodiment-4: zoom lens, 26 elements, 18 to 800 mm, f/3.5 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 26

POSITIONS = {  # focal length, F-number, d12, d18, d20, d23, d25
    1: (18.0, 3.5, 4.13, 15.19, 126.26, 16.46, 9.81),
    2: (120.0, 3.5, 94.35, 16.32, 11.57, 33.36, 16.25),
    3: (800.0, 7.0, 125.23, 17.52, 18.04, 0.99, 10.07),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    20: (0.0, -3.95154e-06, -3.50703e-08, 5.02922e-10, -3.39674e-12, 8.83762e-15),
    24: (-5.07198, -8.38686e-07, 2.41407e-09, -1.50165e-11, 4.40195e-14, -4.7485e-17),
}  # fmt: skip


def rows(d12, d18, d20, d23, d25):
    """Surfaces 1 to 52: radius, thickness, (index, Abbe number)."""
    return [
        (245.391, 3.0, (1.8515, 40.8)),  # 1
        (130.602, 0.59, None),
        (124.136, 12.3, (1.43387, 95.1)),
        (457.274, 0.5, None),
        (269.236, 3.0, (1.51633, 64.1)),  # 5
        (131.716, 2.45, None),
        (142.838, 11.71, (1.43387, 95.1)),
        (770.032, 12.82, None),
        (185.207, 15.23, (1.43387, 95.1)),
        (-463.061, 0.2, None),  # 10
        (109.059, 11.72, (1.43387, 95.1)),
        (273.81, d12, None),
        (400.0, 1.0, (2.001, 29.1)),
        (27.103, 8.22, None),
        (-37.144, 0.9, (1.51633, 64.1)),  # 15
        (-65.161, 2.0, None),
        (52.734, 6.5, (1.85478, 24.8)),
        (-63.26, d18, None),
        (-40.431, 1.1, (1.6516, 58.5)),
        (48.323, d20, None),  # 20
        (-54.438, 1.0, (1.816, 46.6)),
        (54.335, 3.46, (1.85478, 24.8)),
        (-1420.139, d23, None),
        (173.613, 5.61, (1.59522, 67.7)),
        (-55.992, d25, None),  # 25
        (INF, 1.22, None),  # 26: stop
        (135.204, 4.85, (1.497, 81.5)),
        (-239.235, 0.2, None),
        (36.194, 7.99, (1.59522, 67.7)),
        (-209.938, 1.3, (1.8081, 22.8)),  # 30
        (86.146, 1.94, None),
        (90.271, 1.3, (1.6968, 55.5)),
        (28.392, 0.8, None),
        (28.097, 2.75, (1.65412, 39.7)),
        (34.047, 5.53, None),  # 35
        (-146.752, 1.8, (1.6516, 58.5)),
        (-872.689, 35.0, None),
        (32.013, 6.91, (1.59522, 67.7)),
        (-103.038, 2.02, None),
        (89.675, 3.54, (1.43875, 94.9)),  # 40
        (-74.766, 1.2, (1.64, 60.1)),
        (-2576.591, 3.82, None),
        (-26.593, 1.2, (1.6516, 58.5)),
        (-43.007, 4.13, None),
        (-145.035, 1.2, (1.883, 40.8)),  # 45
        (16.882, 6.92, (1.56732, 42.8)),
        (-17.782, 3.0, None),
        (-20.322, 1.2, (1.6516, 58.5)),
        (-140.037, 4.87, None),
        (INF, 33.0, (1.60859, 46.4)),  # 50
        (INF, 13.2, (1.5168, 64.2)),
        (INF, 10.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12517336B2/embodiment-4")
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
