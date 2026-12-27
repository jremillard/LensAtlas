"""US9019618B2/embodiment-1: zoom lens, 13 elements, 16.48 to 77.6 mm, f/3.6 to 4.7. Optiland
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

POSITIONS = {  # focal length, F-number, d5, d10, d12, d18, d24
    1: (16.48, 3.596, 0.8, 3.7968, 8.4905, 4.0127, 13.300285),
    2: (28.978, 3.9945, 8.4432, 3.5566, 4.8844, 2.4642, 21.623275),
    3: (44.9999, 4.3926, 13.8213, 3.2104, 2.8257, 1.7129, 29.578099),
    4: (77.5997, 4.6958, 21.4017, 3.7968, 0.6, 1.2, 38.402581),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (10.0, 1.29508e-05, -3.2705e-08, 2.3361e-10, -7.97594e-13),
    11: (0.0, -2.57674e-05, -1.71718e-07, 2.88656e-09, -5.45824e-11),
    12: (0.0, -3.39268e-05, 0.0, 0.0, 0.0),
    19: (0.0, -6.80801e-05, -1.89726e-07, -1.33019e-09, 1.73523e-12),
    20: (0.0, -1.22738e-05, -3.3003e-07, 0.0, 0.0),
    22: (0.0, 7.09791e-05, 1.96619e-07, -1.02451e-09, -1.10974e-12),
}  # fmt: skip


def rows(d5, d10, d12, d18, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (64.9872, 1.5, (1.92286, 20.8)),  # 1
        (39.2026, 4.49, (1.59282, 68.63)),
        (161.2682, 0.1, None),
        (37.1319, 3.97, (1.755, 52.3)),
        (147.9348, d5, None),  # 5
        (142.3818, 1.4, (1.834, 37.36)),
        (11.5824, 3.81, None),
        (-77.8738, 0.9, (1.7725, 49.62)),
        (10.3837, 4.43, (1.84666, 23.83)),
        (-73.6708, d10, None),  # 10
        (-16.2254, 0.95, (1.6968, 55.34)),
        (-212.0156, d12, None),
        (INF, 0.4, None),  # 13: stop
        (20.4442, 2.77, (1.59282, 68.63)),
        (-65.0686, 0.2, None),  # 15
        (17.8247, 4.09, (1.497, 81.6)),
        (-17.9369, 0.9, (1.90366, 31.13)),
        (130.1516, d18, None),
        (22.2006, 4.0, (1.58913, 61.25)),
        (-33.0262, 11.04, None),  # 20
        (-12.9151, 1.4, (1.91082, 35.25)),
        (-50.972, 0.18, None),
        (42.6426, 3.07, (1.7552, 27.53)),
        (-60.0014, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9019618B2/embodiment-1")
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
