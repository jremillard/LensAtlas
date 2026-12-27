"""US12287467B2/example-14: zoom lens, 16 elements, 18.55 to 193.94 mm, f/3.6 to 6.5. Optiland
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
    1: (18.55, 3.6, 0.8, 23.076, 0.9565, 12.9357, 10.9302),
    2: (52.66, 4.99, 25.6262, 7.9162, 3.826, 10.0662, 28.9652),
    3: (193.94, 6.5, 60.547, 0.7446, 0.9766, 12.9156, 51.0013),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (0.0, 2.8322016e-20, 7.144232e-06, -1.4145808e-06, 8.6246364e-09, 1.262549e-08, -5.8437574e-10, -3.5054511e-11, 1.9497144e-12),
    7: (0.0, 3.7645909e-20, 2.0876617e-05, -7.418353e-06, 9.1597288e-07, -9.2401929e-09, -4.1167945e-09, -1.2633913e-10, 3.3628384e-11),
    11: (0.0, 0.0, 9.8743928e-05, -1.8445487e-05, -2.6755104e-07, 3.4929851e-07, -1.3067646e-08, -1.8534937e-09, 9.7371208e-11),
    12: (0.0, 0.0, 7.2173642e-05, -1.6857344e-05, -2.8135047e-07, 3.1451042e-07, -1.0332085e-08, -1.9056249e-09, 9.5369797e-11),
    14: (0.0, 0.0, -2.728804e-05, 4.6470272e-06, -5.6866578e-07, 1.5287818e-08, 9.9776709e-09, -7.6368326e-10, -1.4237404e-10),
    15: (0.0, 2.1684043e-20, 4.0302994e-05, 3.4559009e-06, 6.9419725e-08, 2.1968653e-08, 1.6545554e-09, -6.406802e-10, -9.402017e-11),
    21: (0.0, 2.7755576e-18, -3.3356633e-05, -2.4146469e-05, 1.0175165e-05, -2.5059461e-06, 3.7199736e-07, -3.1703327e-08, 1.09299e-09),
    22: (0.0, -2.7755576e-18, 4.1453539e-05, -1.7752729e-05, 6.8285906e-06, -1.7011566e-06, 2.5943152e-07, -2.2587065e-08, 7.7614912e-10),
}  # fmt: skip


def rows(d5, d12, d22, d25, d29):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (73.10348, 1.7, (1.6896, 31.14)),  # 1
        (46.56448, 7.51, (1.497, 81.61)),
        (301.42428, 0.15, None),
        (77.33826, 3.936, (1.618, 63.33)),
        (303.37294, d5, None),  # 5
        (37.2472, 1.6, (1.80625, 40.91)),
        (11.68782, 6.794, None),
        (-45.99267, 0.71, (1.72916, 54.67)),
        (14.39307, 6.0, (1.85883, 30)),
        (-35.45877, 0.54, None),  # 10
        (-19.34758, 0.7, (1.854, 40.38)),
        (-100.0036, d12, None),
        (INF, 0.8, None),  # 13: stop
        (16.88821, 3.552, (1.58313, 59.38)),
        (-93.36887, 0.955, None),  # 15
        (39.71527, 4.485, (1.48749, 70.24)),
        (-16.7271, 0.15, None),
        (-29.95648, 0.6, (1.762, 40.1)),
        (11.57835, 3.01, (1.497, 81.54)),
        (24.51871, 2.0, None),  # 20
        (16.61473, 4.781, (1.4971, 81.56)),
        (-22.16255, d22, None),
        (-727.35924, 2.0, (1.85026, 32.27)),
        (-31.92006, 0.61, (1.618, 63.33)),
        (16.7453, d25, None),  # 25
        (-26.34244, 1.0, (1.59551, 39.24)),
        (-96.95542, 0.15, None),
        (40.94173, 3.91, (1.51823, 58.9)),
        (-81.99136, d29, None),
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
    lens = Optic("US12287467B2/example-14")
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
