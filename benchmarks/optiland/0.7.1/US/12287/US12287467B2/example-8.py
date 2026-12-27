"""US12287467B2/example-8: zoom lens, 16 elements, 18.56 to 193.91 mm, f/3.61 to 6.5. Optiland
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
    1: (18.56, 3.61, 0.8, 24.8124, 1.5202, 12.7806, 9.6628),
    2: (52.66, 4.93, 26.8487, 9.3522, 4.3965, 9.9043, 25.3677),
    3: (193.91, 6.5, 59.457, 1.5585, 1.5398, 12.761, 45.636),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (0.0, -1.6184009e-20, -4.6186677e-06, -9.9556002e-07, -3.2958767e-08, 6.2762313e-09, -3.9228446e-10, 2.0303618e-12, 5.2190379e-13),
    7: (0.0, -2.5097273e-20, 1.0391977e-05, -2.4256537e-06, 1.1222168e-07, 1.0990602e-08, -1.5644707e-09, -7.0693502e-11, 4.9857639e-12),
    11: (0.0, 0.0, 1.2172142e-04, -1.6936171e-05, -6.518033e-07, 3.4013061e-07, -1.0647387e-08, -1.7989955e-09, 9.9284552e-11),
    12: (0.0, 8.6736174e-20, 7.6458407e-05, -1.5224891e-05, -7.7109665e-07, 3.0171799e-07, -6.9462819e-09, -1.8194262e-09, 8.3990687e-11),
    14: (0.0, 4.3368087e-20, -2.4382447e-05, 4.7146949e-06, -8.6242528e-07, 1.9035308e-08, 1.2632532e-08, -5.9130805e-10, -1.2541796e-10),
    15: (0.0, 2.1684043e-20, 3.5363981e-05, 2.4110064e-06, -4.3142472e-08, 9.6786553e-09, 5.3467738e-09, -4.8536575e-10, -8.0032464e-11),
    21: (0.0, -5.5511151e-18, -3.5831781e-05, -2.3797785e-05, 1.0240679e-05, -2.5067019e-06, 3.7128934e-07, -3.1620721e-08, 1.0999586e-09),
    22: (0.0, 0.0, 4.5885303e-05, -1.853565e-05, 7.0511517e-06, -1.6941601e-06, 2.5651339e-07, -2.2624023e-08, 8.0634339e-10),
}  # fmt: skip


def rows(d5, d12, d22, d25, d29):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (74.33604, 1.7, (1.72825, 28.46)),  # 1
        (52.03931, 7.51, (1.437, 95.1)),
        (1019.16393, 0.15, None),
        (69.37909, 4.301, (1.59522, 67.73)),
        (240.30144, d5, None),  # 5
        (38.02095, 1.6, (1.854, 40.38)),
        (11.17666, 6.388, None),
        (-69.57968, 0.7, (1.83481, 42.72)),
        (46.15304, 4.985, (1.80809, 22.76)),
        (-22.39544, 0.656, None),  # 10
        (-17.97541, 0.7, (1.854, 40.38)),
        (-76.61644, d12, None),
        (INF, 0.8, None),  # 13: stop
        (16.52046, 4.317, (1.58313, 59.38)),
        (-96.80188, 0.629, None),  # 15
        (35.08851, 4.749, (1.48749, 70.24)),
        (-16.69743, 0.15, None),
        (-25.07416, 0.6, (1.762, 40.1)),
        (11.49486, 3.01, (1.497, 81.54)),
        (23.12636, 2.0, None),  # 20
        (16.32963, 4.992, (1.4971, 81.56)),
        (-21.94226, d22, None),
        (294.60398, 2.0, (1.85026, 32.27)),
        (-38.08535, 0.61, (1.618, 63.33)),
        (15.35656, d25, None),  # 25
        (-31.80299, 1.0, (1.60342, 38.03)),
        (-136.22114, 0.15, None),
        (30.95153, 3.534, (1.51823, 58.9)),
        (273.53517, d29, None),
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
    lens = Optic("US12287467B2/example-8")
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
