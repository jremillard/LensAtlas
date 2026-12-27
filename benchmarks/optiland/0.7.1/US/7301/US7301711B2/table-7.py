"""US7301711B2/table-7: zoom lens, 16 elements, 16.48 to 48.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d5, d15, d21, d28; F/4 is assumed, no result depends on it
    1: (16.48, 4.0, 3.1, 22.66, 5.1, 39.007216),
    2: (28.0, 4.0, 18.0, 11.18, 3.21, 50.927938),
    3: (48.5, 4.0, 36.34, 4.1, 2.0, 65.093625),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-1.0, 1.4926e-05, -2.6934e-08, 4.6606e-11),
    19: (-1.0, -1.0153e-05, -2.6627e-08, 0.0),
    27: (-1.0, -1.19e-05, 1.2828e-08, -4.1448e-11),
    28: (-1.0, 1.1025e-05, 3.3109e-08, -7.9278e-12),
}  # fmt: skip


def rows(d5, d15, d21, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (229.819, 2.4, (1.84666, 23.8)),  # 1: stop
        (86.758, 6.2, (1.713, 53.9)),
        (490.65, 0.2, None),
        (66.686, 5.19, (1.7725, 49.6)),
        (161.314, d5, None),  # 5
        (61.153, 0.1, (1.527, 43.7)),
        (47.58, 1.5, (1.83481, 42.7)),
        (13.634, 7.29, None),
        (-53.077, 1.2, (1.83481, 42.7)),
        (36.117, 0.1, None),  # 10
        (26.693, 6.15, (1.64769, 33.8)),
        (-44.082, 1.49, None),
        (-23.788, 1.22, (1.804, 46.6)),
        (49.598, 3.68, (1.84666, 23.8)),
        (-49.598, d15, None),  # 15
        (48.3, 4.17, (1.497, 81.6)),
        (-147.301, 1.38, None),
        (34.681, 6.39, (1.58636, 60.9)),
        (-88.004, 4.14, None),
        (-23.324, 1.31, (1.834, 37.2)),  # 20
        (552.315, d21, None),
        (37.316, 8.47, (1.497, 81.6)),
        (-37.316, 0.2, None),
        (65.008, 4.86, (1.48749, 70.2)),
        (-65.008, 1.2, (1.80518, 25.4)),  # 25
        (-1420.95, 1.07, None),
        (-1000.0, 2.56, (1.58636, 60.9)),
        (-73.838, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7301711B2/table-7")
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
