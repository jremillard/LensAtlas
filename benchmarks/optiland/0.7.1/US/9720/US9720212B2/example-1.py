"""US9720212B2/example-1: zoom lens, 10 elements, 10.3 to 17.46 mm, f/3.6 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, d7, d11, d13, d19
    1: (10.3, 3.6, 18.9, 2.2, 5.28, 18.711444),
    2: (14.446, 3.8, 6.736, 2.653, 4.827, 23.388432),
    3: (17.46, 4.0, 1.5, 2.531, 4.949, 27.066919),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.314, 4.31224e-05, -1.3222e-07, 2.99819e-10, -2.7839e-13),
    5: (0.0, 7.10349e-05, -8.42565e-07, 4.41042e-09, -1.13098e-11),
    13: (0.0, 6.38833e-05, -2.64152e-06, 1.53106e-07, -3.47671e-09),
    15: (0.0, 1.96739e-04, 3.07661e-07, 6.00068e-10, 1.86436e-11),
}  # fmt: skip


def rows(d7, d11, d13, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (71.6111, 1.8, (1.883, 40.8)),  # 1
        (15.6992, 7.61, None),
        (-295.8593, 1.2, (1.8042, 46.5)),
        (18.3669, 0.15, (1.52421, 51.4)),
        (19.0, 5.19, None),  # 5
        (29.7423, 6.0, (1.7552, 27.5)),
        (-371.9387, d7, None),
        (14.1157, 0.75, (1.91082, 35.3)),
        (8.0114, 4.0, (1.65844, 50.9)),
        (-60.6241, 1.0, None),  # 10
        (INF, d11, None),  # 11: stop
        (-102.4114, 1.0, (1.497, 81.6)),
        (36.0581, d13, None),
        (20.1023, 4.49, (1.618, 63.3)),
        (-10.3835, 0.52, None),  # 15
        (-14.9245, 0.8, (1.91082, 35.3)),
        (21.3111, 0.71, None),
        (60.2211, 3.28, (1.497, 81.6)),
        (-17.4924, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9720212B2/example-1")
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
