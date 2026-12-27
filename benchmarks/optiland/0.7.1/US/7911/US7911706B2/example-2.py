"""US7911706B2/example-2: zoom lens, 12 elements, 4.76 to 16.83 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d8, d13, d19, d24, d28; F/4 is assumed, no result depends on it
    1: (4.76, 4.0, 1.2428, 8.8916, 6.9489, 5.5049, 0.604106),
    2: (10.8344, 4.0, 7.0385, 3.0958, 3.3971, 9.0566, 0.605038),
    3: (16.83, 4.0, 9.0846, 1.05, 1.1, 11.3537, 0.607564),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-4.6294, 1.6073e-05, -4.6863e-07, 4.0036e-09, -2.0969e-11),
    10: (-10.0, 1.5122e-03, -5.1954e-05, 1.0103e-06, 3.8507e-08),
    14: (-0.5482, 1.7174e-04, 1.984e-05, 1.6119e-08, 4.3659e-08),
    21: (5.5379, 8.9943e-04, 2.2966e-05, -4.2505e-07, 8.1325e-08),
}  # fmt: skip


def rows(d8, d13, d19, d24, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (24.0157, 0.8, (1.94594, 17.98)),  # 1
        (8.8935, 1.93, None),
        (21.2986, 0.8, (2.00069, 25.46)),
        (16.1029, 1.5, None),
        (INF, 9.6, (1.883, 40.76)),  # 5
        (INF, 0.3, None),
        (19.6885, 2.55, (1.77377, 47.17)),
        (-16.7162, d8, None),
        (-71.9418, 0.8, (1.85135, 40.1)),
        (9.2063, 1.22, None),  # 10
        (-14.8404, 0.8, (1.816, 46.62)),
        (10.8518, 1.31, (1.94594, 17.98)),
        (-67.4208, d13, None),
        (5.9953, 1.45, (1.58913, 61.25)),
        (-36.9608, 0.5, None),  # 15
        (INF, 0.5, None),  # 16: stop
        (13.8168, 1.85, (1.64, 60.08)),
        (-4.0035, 0.8, (1.83481, 42.71)),
        (8.2259, d19, None),
        (11.913, 2.09, (1.58913, 61.25)),  # 20
        (-11.2129, 0.2, None),
        (5.9451, 2.05, (1.497, 81.54)),
        (64.9268, 0.8, (1.84666, 23.78)),
        (5.6786, d24, None),
        (INF, 0.55, (1.54437, 70.51)),  # 25
        (INF, 0.4, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7911706B2/example-2")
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
