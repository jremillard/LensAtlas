"""US12287467B2/example-9: zoom lens, 16 elements, 18.55 to 193.89 mm, f/3.61 to 6.51. Optiland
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
    1: (18.55, 3.61, 0.8, 24.7887, 1.5475, 12.8107, 9.6528),
    2: (52.65, 4.95, 26.7422, 9.3171, 4.424, 9.9342, 25.4492),
    3: (193.89, 6.51, 59.5664, 1.5273, 1.5673, 12.7909, 45.4714),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (0.0, 3.2368018e-20, -5.5454768e-06, -9.6967296e-07, -2.5730561e-08, 6.1615797e-09, -4.1836653e-10, 2.2001503e-12, 5.568967e-13),
    7: (0.0, -3.7645909e-20, 9.5941331e-06, -2.5883204e-06, 1.3088713e-07, 1.2201681e-08, -1.7200827e-09, -7.3731598e-11, 5.4382939e-12),
    11: (0.0, 0.0, 1.2054304e-04, -1.6966009e-05, -6.2160828e-07, 3.4051477e-07, -1.0969639e-08, -1.8003829e-09, 1.0054963e-10),
    12: (0.0, 0.0, 7.5289618e-05, -1.520959e-05, -7.4320145e-07, 3.0169761e-07, -7.2372344e-09, -1.8196497e-09, 8.5106687e-11),
    14: (0.0, 4.3368087e-20, -2.4623157e-05, 4.7327157e-06, -8.5746237e-07, 1.8845198e-08, 1.2588562e-08, -5.9061708e-10, -1.252959e-10),
    15: (0.0, -2.1684043e-20, 3.5200088e-05, 2.4102738e-06, -4.3755605e-08, 9.8424141e-09, 5.3647137e-09, -4.8609583e-10, -8.0074437e-11),
    21: (0.0, -4.1633363e-18, -3.5059947e-05, -2.3874311e-05, 1.02248e-05, -2.5056275e-06, 3.7142963e-07, -3.162587e-08, 1.0995136e-09),
    22: (0.0, 0.0, 4.6141794e-05, -1.8549272e-05, 7.0413916e-06, -1.6944183e-06, 2.5662454e-07, -2.2622108e-08, 8.05891e-10),
}  # fmt: skip


def rows(d5, d12, d22, d25, d29):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (73.90783, 1.7, (1.72825, 28.46)),  # 1
        (52.39567, 7.51, (1.4139, 100.82)),
        (1331.8931, 0.15, None),
        (68.52761, 4.375, (1.59522, 67.73)),
        (252.53888, d5, None),  # 5
        (37.98215, 1.6, (1.854, 40.38)),
        (11.17108, 6.405, None),
        (-69.37635, 0.7, (1.83481, 42.72)),
        (47.02659, 4.97, (1.80809, 22.76)),
        (-22.40343, 0.658, None),  # 10
        (-17.98027, 0.7, (1.854, 40.38)),
        (-75.69489, d12, None),
        (INF, 0.8, None),  # 13: stop
        (16.53163, 4.311, (1.58313, 59.38)),
        (-96.29985, 0.656, None),  # 15
        (35.33126, 4.736, (1.48749, 70.24)),
        (-16.6682, 0.15, None),
        (-24.97859, 0.6, (1.762, 40.1)),
        (11.52003, 3.01, (1.497, 81.54)),
        (23.14806, 2.0, None),  # 20
        (16.36129, 4.989, (1.4971, 81.56)),
        (-21.92208, d22, None),
        (287.44316, 2.0, (1.85026, 32.27)),
        (-38.46553, 0.61, (1.618, 63.33)),
        (15.40833, d25, None),  # 25
        (-32.05887, 1.0, (1.60342, 38.03)),
        (-126.15262, 0.15, None),
        (30.70326, 3.436, (1.51823, 58.9)),
        (193.1747, d29, None),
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
    lens = Optic("US12287467B2/example-9")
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
