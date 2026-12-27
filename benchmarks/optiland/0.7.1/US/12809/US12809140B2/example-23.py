"""US12809140B2/example-23: zoom lens, 20 elements, 50.69 to 133.68 mm, f/2.88. Optiland 0.7.1.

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
    1: (50.69, 2.88, 1.9301, 18.9509, 4.5703, 25.0938),
    2: (90.7, 2.89, 26.3721, 12.6928, 4.0758, 7.4044),
    3: (133.68, 2.88, 38.1023, 2.9664, 5.4586, 4.0178),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    22: (0.0, -5.2309398e-20, -1.6585238e-05, 4.9516033e-06, -1.6177979e-06, 1.5356389e-07, 2.7788153e-08, -6.673599e-09, -1.0376256e-10, 1.195344e-10, -3.5637837e-12, -1.2300569e-12, 6.4765759e-14, 7.4805475e-15, -4.9765582e-16, -2.5094568e-17, 1.8996551e-18, 3.5832547e-20, -2.943945e-21),
    23: (0.0, 8.3695036e-20, 1.0402752e-05, -6.3116604e-06, 1.8338722e-06, -1.0559057e-07, -5.2043591e-08, 7.6778254e-09, 6.4397142e-10, -1.7023964e-10, -1.8239833e-12, 1.9397019e-12, -3.8276948e-14, -1.2345628e-14, 4.443717e-16, 4.2021255e-17, -1.9266349e-18, -5.9917345e-20, 3.1279147e-21),
    34: (0.0, 4.4955581e-19, 6.8026797e-04, 2.4736283e-05, -2.4844952e-05, 1.1594034e-06, 5.8433503e-07, -8.1829559e-08, -7.3190818e-09, 2.2098596e-09, 7.5658455e-12, -3.2855276e-11, 1.1168137e-12, 2.8062293e-13, -1.5539514e-14, -1.287155e-15, 8.970322e-17, 2.4508594e-18, -1.9734155e-19),
    35: (0.0, 3.0458794e-19, 6.6767551e-04, 4.8838814e-05, -3.1946484e-05, 2.1592376e-06, 6.8835801e-07, -1.3377722e-07, -4.2540603e-09, 3.0378521e-09, -1.0104565e-10, -3.7425186e-11, 2.4486683e-12, 2.6565638e-13, -2.3317805e-14, -1.0262862e-15, 1.1028415e-16, 1.6766219e-18, -2.1523092e-19),
}  # fmt: skip


def rows(d5, d12, d17, d20):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (111.6729, 1.9593, (1.91082, 35.25)),  # 1
        (71.5163, 7.4328, (1.437, 95.1)),
        (-323.3647, 0.2615, None),
        (66.3495, 5.9548, (1.437, 95.1)),
        (1154.9484, d5, None),  # 5
        (228.477, 3.3461, (1.437, 95.1)),
        (-116.5523, 2.7277, None),
        (1683.1553, 1.023, (1.59282, 68.62)),
        (22.1753, 1.9325, (1.92286, 18.9)),
        (27.5153, 4.7773, None),  # 10
        (-35.2258, 0.7608, (1.755, 52.32)),
        (615.3319, d12, None),
        (172.3992, 2.8252, (1.883, 40.8)),
        (-78.4819, 0.1, None),
        (39.6968, 0.9584, (1.95906, 17.47)),  # 15
        (18.4975, 7.2492, (1.72916, 54.67)),
        (49.4207, d17, None),
        (-198.8249, 0.9014, (1.744, 44.79)),
        (23.8907, 3.8583, (1.95906, 17.47)),
        (91.6373, d20, None),  # 20
        (INF, 1.3, None),  # 21: stop
        (19.877, 6.7092, (1.4971, 81.56)),
        (-7389.3771, 0.0998, None),
        (594.667, 2.0, (1.95906, 17.47)),
        (-376.6232, 0.1, None),  # 25
        (28.9176, 0.8506, (1.8061, 40.93)),
        (12.9177, 4.1758, (1.55032, 75.5)),
        (19.9999, 12.7441, None),
        (-133.7595, 3.0, (1.59282, 68.62)),
        (-26.3664, 1.0, (1.95906, 17.47)),  # 30
        (-41.8091, 0.1, None),
        (25.4121, 3.0, (1.744, 44.79)),
        (71.4235, 2.4923, None),
        (-35.0436, 1.0759, (1.4971, 81.56)),
        (91.6419, 32.9717, None),  # 35
        (INF, 2.85, (1.51633, 64.14)),
        (INF, 1.0067, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12809140B2/example-23")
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
    # From surface 35, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[34:-1])
    )
print(json.dumps(out))
