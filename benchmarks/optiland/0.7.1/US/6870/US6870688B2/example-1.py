"""US6870688B2/example-1: zoom lens, 9 elements, 7.4 to 21.3 mm, f/2.8 to 4.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d15, d21
    1: (7.4, 2.8, 25.0716, 6.7504, 1.0272),
    2: (12.5, 3.5, 11.2706, 12.5982, 1.0273),
    3: (21.3, 4.7, 3, 22.6956, 1.0196),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    2: (-0.9, 0.00012731, 1.3432e-06, -7.3559e-09, 1.3054e-10),
    8: (0.0, -0.00011327, -1.12e-06, 1.6579e-08, -7.0021e-10),
    16: (0.0, -2.5282e-05, 1.9286e-06, -4.8517e-08, 5.5036e-10),
}


def rows(d6, d15, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (26.0783, 1.5, (1.74014, 49.18)),  # 1
        (7.6961, 5.8, None),
        (-155.8785, 0.9, (1.58913, 61.18)),
        (31.7824, 0.55, None),
        (16.8801, 2.2, (1.80518, 25.43)),  # 5
        (44.0584, d6, None),
        (INF, 1.9, None),  # 7: stop
        (8.8511, 2.45, (1.6935, 53.22)),
        (-166.6376, 0.1, None),
        (13.4713, 2.3, (1.713, 53.85)),  # 10
        (-13.4713, 0.9, (1.8044, 39.59)),
        (6.8062, 0.8, None),
        (22.1392, 0.9, (1.834, 37.17)),
        (6.5885, 2.45, (1.60311, 60.68)),
        (-34.6543, d15, None),  # 15
        (17.0899, 2.4, (1.58313, 59.62)),
        (46.4912, 1.8, None),
        (INF, 2.76, (1.4585, 68)),
        (INF, 1.441, None),
        (INF, 0.5, (1.5168, 64.2)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US6870688B2/example-1")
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
