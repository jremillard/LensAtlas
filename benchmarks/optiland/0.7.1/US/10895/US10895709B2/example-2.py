"""US10895709B2/example-2: zoom lens, 9 elements, 7.64 to 8.49 mm, f/2.77 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11  # not given in the patent

POSITIONS = {  # focal length, F-number, d8, d10, d16, d18
    1: (7.64, 2.77, 7.03, 45.19, 0.16, 19.48),
    2: (8.49, 2.88, 24.1, 11.66, 6.25, 15.45),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (100.496, -4.72863e-06, -9.63841e-09, 2.20544e-11, -5.91022e-14, 0.0),
    10: (0.946797, 4.57154e-06, 5.29316e-09, -4.67089e-12, 6.43843e-14, -5.45576e-17),
    12: (0.0, -1.19114e-05, -1.4366e-09, -2.68917e-10, 0.0, 0.0),
    18: (0.0, 3.65423e-06, -3.001e-08, -6.18983e-10, 1.45808e-12, 0.0),
}  # fmt: skip


def rows(d8, d10, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (132.714, 2.0, (1.48749, 70.2)),  # 1
        (33.585, 10.54, None),
        (53.406, 1.5, (1.67529, 59.3)),
        (24.11, 19.01, None),
        (-50.122, 1.5, (1.43875, 94.7)),  # 5
        (22.866, 6.75, None),
        (65.611, 3.79, (1.77104, 49.6)),
        (191.883, d8, None),
        (-44.898, 7.41, (1.43875, 94.7)),
        (-29.515, d10, None),  # 10
        (INF, 0.5, None),  # 11: stop
        (19.205, 2.4, (1.6223, 64.7)),
        (178.006, 13.08, None),
        (27.239, 1.6, (1.89246, 28.4)),
        (11.257, 5.07, (1.43875, 94.7)),  # 15
        (-586.919, d16, None),
        (28.11, 3.0, (1.55332, 71.7)),
        (118.344, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10895709B2/example-2")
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
