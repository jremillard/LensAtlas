"""US7248416B2/table-7: zoom lens, 17 elements, 12.3 to 34.5 mm, f/3.6 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, d8, d15, d21, d29
    1: (12.3, 3.6, 33.28, 2.75, 6.09, 37.889503),
    2: (20.0, 4.1, 14.13, 5.97, 5.2, 46.915602),
    3: (34.5, 4.6, 2.5, 11.25, 2.2, 63.598854),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.6314e-05, -2.3372e-08, 2.8111e-11, -1.2557e-14),
    6: (0.0, 1.5008e-05, -3.956e-08, -4.4122e-11, 4.2243e-13),
    27: (0.0, -1.2831e-05, -1.8041e-08, 1.4011e-10, 0.0),
}  # fmt: skip


def rows(d8, d15, d21, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (117.127, 2.1, (1.7725, 49.6)),  # 1
        (29.886, 4.14, None),
        (50.059, 1.7, (1.73126, 53)),
        (21.41, 12.11, None),
        (-135.838, 1.95, (1.74534, 53)),  # 5
        (27.089, 2.49, None),
        (29.994, 3.64, (1.82555, 24.6)),
        (120.872, d8, None),
        (INF, 1.44, None),  # 9: stop
        (29.694, 1.0, (1.80518, 25.4)),  # 10
        (16.604, 3.96, (1.52367, 49.8)),
        (-141.762, 0.1, None),
        (27.47, 4.9, (1.497, 81.6)),
        (-18.337, 1.0, (1.8004, 42.2)),
        (-29.306, d15, None),  # 15
        (-44.364, 2.53, (1.84666, 23.8)),
        (-13.71, 1.0, (1.81674, 38)),
        (438.367, 0.93, None),
        (-34.805, 1.0, (1.804, 46.6)),
        (23.818, 2.2, (1.80518, 25.4)),  # 20
        (-194.537, d21, None),
        (97.963, 4.33, (1.497, 81.6)),
        (-17.216, 0.1, None),
        (-53.058, 5.03, (1.48749, 70.2)),
        (-12.949, 1.0, (1.80518, 25.4)),  # 25
        (-41.506, 0.1, None),
        (-292.968, 0.1, (1.52972, 42.7)),
        (-39.18, 1.12, (1.48749, 70.2)),
        (-46.99, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7248416B2/table-7")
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
