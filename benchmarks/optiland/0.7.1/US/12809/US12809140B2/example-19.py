"""US12809140B2/example-19: zoom lens, 19 elements, 50.3 to 132.63 mm, f/2.89. Optiland 0.7.1.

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
    1: (50.3, 2.89, 3.1489, 14.6182, 4.0632, 31.0713),
    2: (89.99, 2.89, 25.6848, 9.3901, 5.6572, 12.1694),
    3: (132.63, 2.89, 35.207, 2.9829, 10.7284, 3.9833),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    22: (0.0, 1.5692819e-20, -6.9866395e-06, 5.4016818e-07, -9.6338946e-08, 2.2264375e-08, -9.6824778e-09, 1.197103e-09, 1.9426192e-10, -4.704672e-11, -4.9805084e-13, 6.5384918e-13, -1.8927065e-14, -4.5538447e-15, 2.2012469e-16, 1.5953108e-17, -9.6288025e-19, -2.2403729e-20, 1.5465451e-21),
    23: (0.0, -4.1847518e-20, 1.441075e-05, -2.2585509e-06, 5.5849457e-07, 1.590534e-08, -2.8735475e-08, 2.4898394e-09, 5.7742514e-10, -9.1159406e-11, -4.2678115e-12, 1.3249571e-12, -6.9131692e-15, -9.8125643e-15, 2.9104896e-16, 3.6897661e-17, -1.620224e-18, -5.6023193e-20, 2.9866825e-21),
    32: (0.0, 3.7462984e-20, 2.3616448e-04, 2.8269927e-05, -1.0339119e-05, -1.4830667e-06, 3.7842441e-07, 4.5548135e-08, -1.0853338e-08, -8.1902152e-10, 2.0530042e-10, 8.6775584e-12, -2.4307723e-12, -5.3806805e-14, 1.7440817e-14, 1.8614128e-16, -7.0065506e-17, -2.9502806e-19, 1.2245072e-19),
    33: (0.0, -4.568819e-20, 2.6432022e-04, 3.8595172e-05, -1.2367415e-05, -1.5303119e-06, 4.3991979e-07, 4.1904663e-08, -1.1572767e-08, -7.9160134e-10, 2.1228049e-10, 9.8179718e-12, -2.5924136e-12, -7.4912728e-14, 1.98494e-14, 3.1533694e-16, -8.5398225e-17, -5.5746008e-19, 1.5623101e-19),
}  # fmt: skip


def rows(d5, d12, d17, d20):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (85.2488, 1.9496, (1.90366, 31.34)),  # 1
        (61.568, 7.5625, (1.437, 95.1)),
        (-1102.4691, 0.2615, None),
        (59.3816, 5.9238, (1.437, 95.1)),
        (338.9463, d5, None),  # 5
        (-709.3084, 2.1694, (1.437, 95.1)),
        (-130.1013, 2.7056, None),
        (357.3452, 1.0161, (1.59282, 68.62)),
        (17.8654, 2.6438, (1.85896, 22.73)),
        (23.8847, 4.9065, None),  # 10
        (-41.7686, 0.7536, (1.7725, 49.6)),
        (184.2881, d12, None),
        (110.5347, 2.6123, (1.95906, 17.47)),
        (-135.4228, 0.1, None),
        (59.8947, 0.9533, (1.95906, 17.47)),  # 15
        (24.2581, 6.6816, (1.60311, 60.64)),
        (-71.0964, d17, None),
        (-52.0067, 0.8921, (1.54072, 47.23)),
        (25.5584, 2.7064, (2.00069, 25.46)),
        (47.1663, d20, None),  # 20
        (INF, 1.3, None),  # 21: stop
        (21.823, 5.83, (1.4971, 81.56)),
        (-84.5352, 0.0998, None),
        (52.2545, 0.8505, (1.883, 39.22)),
        (15.6947, 6.4987, (1.59282, 68.62)),  # 25
        (-93.6867, 2.4999, None),
        (130.2762, 3.0212, (1.51742, 52.43)),
        (-28.7105, 0.666, (1.56883, 56.36)),
        (25.4532, 13.687, None),
        (38.9255, 4.4096, (1.5927, 35.31)),  # 30
        (-32.388, 0.1, None),
        (-84.1667, 1.0676, (1.61881, 63.85)),
        (23.2375, 25.4621, None),
        (INF, 2.85, (1.51633, 64.14)),
        (INF, 0.9996, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12809140B2/example-19")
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
