"""US12809140B2/example-28: zoom lens, 19 elements, 50.55 to 133.29 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 21

POSITIONS = {  # focal length, F-number, d5, d12, d17, d20
    1: (50.55, 2.9, 2.955, 20.6318, 4.0574, 26.6857),
    2: (90.44, 2.9, 27.0104, 12.013, 4.8407, 10.4658),
    3: (133.29, 2.9, 36.8993, 2.9709, 11.4678, 2.992),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    22: (0.0, -2.0923759e-20, -8.4997883e-06, -1.64435e-06, 8.4053292e-07, -1.8626751e-07, -6.7089817e-09, 7.3547479e-09, -3.8297544e-10, -1.376548e-10, 1.2188039e-11, 1.3901803e-12, -1.5672613e-13, -7.8725273e-15, 1.0511437e-15, 2.3665561e-17, -3.6537453e-18, -2.9481773e-20, 5.2095215e-21),
    23: (0.0, 4.1847518e-20, 1.2364e-05, -3.6796892e-06, 1.3749105e-06, -2.1798449e-07, -1.7201635e-08, 8.5897454e-09, -1.953241e-10, -1.704064e-10, 1.049395e-11, 1.9078684e-12, -1.5893851e-13, -1.2206507e-14, 1.1969188e-15, 4.1760956e-17, -4.5809631e-18, -5.9357134e-20, 7.1109535e-21),
    32: (0.0, -2.9970387e-19, 5.01384e-05, 1.1615459e-04, -1.8880515e-05, -4.6603848e-06, 1.2469893e-06, 6.7037292e-08, -3.8430788e-08, 5.702496e-10, 6.3804116e-10, -3.2089322e-11, -5.7827984e-12, 4.3374721e-13, 2.5522196e-14, -2.6137913e-15, -2.8490598e-17, 6.0511058e-18, -8.7949929e-20),
    33: (0.0, 6.0917587e-20, 8.3524707e-05, 1.0532429e-04, -1.5891779e-05, -3.5946508e-06, 6.6186692e-07, 1.0732027e-07, -1.9636641e-08, -2.3297717e-09, 4.0637583e-10, 3.2307225e-11, -5.4501192e-12, -2.6679573e-13, 4.4271095e-14, 1.191084e-15, -1.962031e-16, -2.2098275e-18, 3.6180238e-19),
}  # fmt: skip


def rows(d5, d12, d17, d20):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (82.5236, 1.9481, (1.83481, 42.74)),  # 1
        (59.2766, 8.261, (1.437, 95.1)),
        (-471.1597, 0.2615, None),
        (61.2514, 5.3196, (1.437, 95.1)),
        (236.6255, d5, None),  # 5
        (852.9334, 2.5555, (1.437, 95.1)),
        (-129.2719, 1.7562, None),
        (564.2761, 1.0105, (1.59282, 68.62)),
        (19.6024, 2.5918, (1.85025, 30.05)),
        (27.7137, 4.0042, None),  # 10
        (-54.323, 0.7531, (1.816, 46.62)),
        (79.3273, d12, None),
        (40.3875, 3.4044, (1.95906, 17.47)),
        (1409.8874, 0.1, None),
        (113.2473, 0.9568, (2.00272, 19.32)),  # 15
        (23.2394, 7.2085, (1.497, 81.61)),
        (-58.452, d17, None),
        (-43.69, 0.8888, (1.497, 81.61)),
        (41.8068, 2.5651, (2.00069, 25.46)),
        (169.3806, d20, None),  # 20
        (INF, 1.3, None),  # 21: stop
        (24.4044, 4.5634, (1.61881, 63.85)),
        (-1532.2689, 0.4239, None),
        (50.7223, 0.8331, (1.85896, 22.73)),
        (18.6052, 6.1487, (1.59282, 68.62)),  # 25
        (-49.5796, 1.9998, None),
        (603.3841, 2.961, (2.00069, 25.46)),
        (-28.3457, 0.6954, (1.83481, 42.74)),
        (18.0775, 13.3715, None),
        (26.059, 3.9042, (1.64769, 33.79)),  # 30
        (-110.1095, 1.4998, None),
        (313.9462, 1.0677, (1.80139, 45.45)),
        (27.3536, 25.5025, None),
        (INF, 2.85, (1.51633, 64.14)),
        (INF, 1.0266, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12809140B2/example-28")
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
    # From surface 33, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[32:-1])
    )
print(json.dumps(out))
