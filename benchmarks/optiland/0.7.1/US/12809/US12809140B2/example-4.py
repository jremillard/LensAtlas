"""US12809140B2/example-4: zoom lens, 18 elements, 48.36 to 127.62 mm, f/2.88 to 2.9. Optiland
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

POSITIONS = {  # focal length, F-number, d5, d12, d20, d25
    1: (48.36, 2.88, 1.9968, 17.2747, 2.0001, 8.9914),
    2: (74.43, 2.88, 33.5598, 11.8158, 3.2287, 7.0738),
    3: (127.62, 2.9, 58.0003, 2.9919, 5.7953, 4.9806),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    6: (0.0, 2.0870851e-05, -1.0113707e-08, 1.2819148e-10, -5.0512587e-13, 2.8980111e-15, -7.2128287e-18, 1.5620258e-20),
    7: (0.0, 2.3307273e-05, -8.9008957e-09, 1.9460301e-10, -1.2549123e-12, 9.8009151e-15, -3.6608222e-17, 8.5275056e-20),
    11: (0.0, -1.7725316e-06, -1.1244366e-08, 2.6060512e-11, 2.4645485e-13, 8.7508926e-16, 5.4839203e-18, -1.9282598e-20),
    12: (0.0, -7.6540485e-06, 5.9521692e-09, -3.068867e-13, 1.1936443e-14, 5.1434042e-16, 2.6181814e-18, -1.517925e-20),
    14: (0.0, -1.7111347e-05, 7.2509283e-09, -1.7425347e-11, -3.1465898e-13, 2.8992503e-16, -6.0065057e-19, -1.7770492e-20),
    15: (0.0, 1.0686273e-05, 1.1311766e-08, -7.4493915e-12, 2.9358158e-14, -3.6831022e-16, -2.2579542e-18, -9.3306622e-21),
    26: (0.0, -3.3006038e-06, -6.8880967e-09, 3.8639285e-11, -1.220263e-13, 3.0860469e-16, 3.8864598e-21, -3.4655292e-21),
    27: (0.0, 1.9774661e-06, -9.2195203e-09, 3.7779046e-11, -7.8182003e-14, 3.5992858e-16, -1.3381725e-18, -3.5834315e-22),
}  # fmt: skip


def rows(d5, d12, d20, d25):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (112.5378, 2.2498, (1.9165, 31.6)),  # 1
        (64.2134, 7.0199, (1.497, 81.54)),
        (279.031, 0.1999, None),
        (76.4118, 6.7998, (1.43875, 94.66)),
        (-665.0768, d5, None),  # 5
        (67.9408, 2.1606, (2.00178, 19.32)),
        (61.7076, 3.7932, None),
        (-238.8919, 1.1098, (1.497, 81.54)),
        (26.5642, 3.4998, (1.98613, 16.48)),
        (37.9008, 10.0919, None),  # 10
        (-26.0477, 1.1, (1.51633, 64.06)),
        (73.3224, d12, None),
        (INF, 1.3, None),  # 13: stop
        (48.0953, 5.4331, (1.4971, 81.56)),
        (-35.9908, 0.5784, None),  # 15
        (64.1146, 10.0102, (1.43875, 94.66)),
        (-24.9998, 1.4388, (1.95906, 17.47)),
        (-29.2832, 0.1, None),
        (-90.0654, 3.8959, (1.497, 81.54)),
        (-34.0355, d20, None),  # 20
        (657.8134, 4.1285, (2.0509, 26.94)),
        (-36.0388, 0.9601, (1.84666, 23.78)),
        (29.9262, 4.3445, None),
        (-39.9712, 1.0, (1.95375, 32.32)),
        (164.2657, d25, None),  # 25
        (52.5133, 5.0, (2.00178, 19.32)),
        (-58.1718, 11.9572, None),
        (136.0172, 3.8367, (1.51742, 52.43)),
        (-39.6957, 0.9998, (2.00069, 25.46)),
        (31.1927, 4.855, (1.51742, 52.43)),  # 30
        (-113.3294, 18.3026, None),
        (INF, 2.85, (1.54763, 54.98)),
        (INF, 1.0161, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12809140B2/example-4")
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
    # From surface 31, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[30:-1])
    )
print(json.dumps(out))
