"""US11454789B2/example-1: zoom lens, 16 elements, 18.56 to 193.94 mm, f/3.61 to 6.51. Optiland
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
    1: (18.56, 3.61, 0.8, 24.6282, 1.5425, 12.9376, 9.4201),
    2: (52.66, 4.92, 26.9745, 9.3161, 4.4166, 10.0635, 25.3177),
    3: (193.94, 6.51, 59.5779, 1.5664, 1.5699, 12.9102, 46.1454),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (0.0, 2.8322016e-20, -6.9718629e-06, -1.1203176e-06, 3.5096625e-09, 7.5943066e-09, -5.4407844e-10, -6.9778758e-13, 7.0631617e-13),
    7: (0.0, 3.7645909e-20, 5.4470844e-06, -2.7045984e-06, 1.1248556e-07, 1.3796185e-08, -1.5949152e-09, -7.4096275e-11, 5.4695469e-12),
    11: (0.0, 0.0, 1.052181e-04, -1.7363055e-05, -3.278012e-07, 3.4423607e-07, -1.3544676e-08, -1.8198073e-09, 1.083693e-10),
    12: (0.0, 0.0, 6.0569616e-05, -1.5672296e-05, -4.4257528e-07, 3.0666628e-07, -9.9480263e-09, -1.8442006e-09, 9.3550831e-11),
    14: (0.0, 0.0, -2.5388318e-05, 4.4228139e-06, -8.0990608e-07, 1.7396541e-08, 1.145896e-08, -5.8424825e-10, -1.2002775e-10),
    15: (0.0, 2.1684043e-20, 3.7818969e-05, 2.3364345e-06, 3.4604176e-08, 1.1945631e-08, 2.9106172e-09, -4.8712067e-10, -6.2927652e-11),
    21: (0.0, 2.7755576e-18, -3.5667218e-05, -2.3566153e-05, 1.024228e-05, -2.5067482e-06, 3.721086e-07, -3.1632712e-08, 1.092451e-09),
    22: (0.0, -2.7755576e-18, 4.6756192e-05, -1.8725677e-05, 7.0843781e-06, -1.6842049e-06, 2.5602515e-07, -2.2678637e-08, 8.0898304e-10),
}  # fmt: skip


def rows(d5, d12, d22, d25, d29):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (75.02032, 1.7, (1.72825, 28.46)),  # 1
        (50.13104, 7.51, (1.497, 81.61)),
        (510.53677, 0.15, None),
        (73.75751, 3.981, (1.618, 63.33)),
        (229.19362, d5, None),  # 5
        (36.98327, 1.6, (1.80625, 40.91)),
        (10.91515, 6.603, None),
        (-78.27387, 0.7, (1.83481, 42.72)),
        (42.80686, 4.977, (1.80809, 22.76)),
        (-22.83176, 0.555, None),  # 10
        (-18.17986, 0.7, (1.854, 40.38)),
        (-98.96139, d12, None),
        (INF, 0.8, None),  # 13: stop
        (16.30902, 4.952, (1.58313, 59.38)),
        (-85.8903, 0.286, None),  # 15
        (38.33295, 4.761, (1.48749, 70.24)),
        (-15.9967, 0.15, None),
        (-23.42644, 0.6, (1.762, 40.1)),
        (11.62375, 3.01, (1.497, 81.54)),
        (24.0796, 2.0, None),  # 20
        (16.2811, 4.966, (1.4971, 81.56)),
        (-22.06601, d22, None),
        (337.02262, 2.0, (1.85026, 32.27)),
        (-37.12616, 0.61, (1.618, 63.33)),
        (15.46337, d25, None),  # 25
        (-32.34946, 1.0, (1.59551, 39.24)),
        (-165.15771, 0.15, None),
        (31.55363, 3.713, (1.51823, 58.9)),
        (831.30892, d29, None),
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
    lens = Optic("US11454789B2/example-1")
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
