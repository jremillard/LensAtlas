"""US7301711B2/table-11: zoom lens, 16 elements, 16.48 to 48.5 mm. Optiland 0.7.1.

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
    1: (16.48, 4.0, 3.1, 20.76, 5.39, 39.002704),
    2: (28.0, 4.0, 17.89, 10.31, 2.8, 51.004254),
    3: (48.5, 4.0, 36.27, 3.9, 1.27, 65.080874),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 1.7834e-05, -2.4983e-08, 8.4108e-11),
    19: (0.0, -6.7065e-06, -2.73e-08, 0.0),
    27: (0.0, -2.0218e-05, -2.73e-08, 1.0251e-10),
    28: (0.0, -1.691e-07, -4.1153e-09, 1.4111e-10),
}  # fmt: skip


def rows(d5, d15, d21, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (228.853, 2.4, (1.84666, 23.8)),  # 1: stop
        (90.908, 6.36, (1.713, 53.9)),
        (868.199, 0.2, None),
        (66.977, 4.95, (1.7725, 49.6)),
        (143.503, d5, None),  # 5
        (69.698, 0.1, (1.52972, 42.7)),
        (50.745, 1.45, (1.83481, 42.7)),
        (13.792, 6.68, None),
        (-48.189, 1.2, (1.83481, 42.7)),
        (44.128, 0.34, None),  # 10
        (29.394, 6.7, (1.64769, 33.8)),
        (-39.787, 1.14, None),
        (-22.186, 1.2, (1.804, 46.6)),
        (50.962, 3.51, (1.84666, 23.8)),
        (-50.962, d15, None),  # 15
        (55.754, 3.71, (1.497, 81.6)),
        (-122.733, 0.2, None),
        (34.402, 6.4, (1.58636, 60.9)),
        (-67.745, 4.82, None),
        (-22.339, 1.25, (1.834, 37.2)),  # 20
        (719.208, d21, None),
        (35.999, 8.16, (1.497, 81.6)),
        (-35.999, 0.62, None),
        (1796.044, 1.2, (1.80518, 25.4)),
        (62.947, 4.67, (1.48749, 70.2)),  # 25
        (-62.947, 0.3, None),
        (-500.0, 4.77, (1.58636, 60.9)),
        (-65.096, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7301711B2/table-11")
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
