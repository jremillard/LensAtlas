"""US12800890B2/example-1: zoom lens, 10 elements, 14.4 to 29.1 mm, f/4.1 to 6.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, d8, d17, d19
    1: (14.4, 4.1, 16.11, 1.84, 10.29),
    2: (20.07, 5.05, 8.43, 1.0, 18.81),
    3: (29.1, 6.4, 0.74, 6.15, 21.35),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -8.94309e-05, 7.11824e-07, -3.52027e-09),
    4: (0.0, -1.48535e-04, 6.59805e-07, -5.15433e-09),
    18: (0.0, 2.68346e-04, 2.81044e-06, -9.40023e-08),
    19: (0.0, 2.67097e-04, 1.59679e-06, -5.1174e-08),
}  # fmt: skip


def rows(d8, d17, d19):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (114.124, 1.0, (1.7725, 49.6)),  # 1
        (12.042, 4.29, None),
        (43.105, 2.5, (1.5311, 55.9)),
        (20.966, 1.99, None),
        (35.204, 2.9, (1.77047, 29.7)),  # 5
        (-114.527, 1.97, None),
        (-32.492, 1.0, (1.497, 81.5)),
        (-70.456, d8, None),
        (18.171, 1.94, (1.7725, 49.6)),
        (-529.066, 2.48, None),  # 10
        (INF, 1.38, None),  # 11: stop
        (12.421, 1.79, (1.59282, 68.6)),
        (44.069, 0.36, None),
        (-46.037, 1.0, (1.68893, 31.1)),
        (10.684, 0.48, None),  # 15
        (25.111, 3.36, (1.59282, 68.6)),
        (-21.982, d17, None),
        (-18.435, 2.0, (1.5311, 55.9)),
        (-32.813, d19, None),
        (-120.0, 4.59, (1.63854, 55.4)),  # 20
        (-29.908, 11.78, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12800890B2/example-1")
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
