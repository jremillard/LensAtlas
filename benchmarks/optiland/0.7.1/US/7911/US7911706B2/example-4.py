"""US7911706B2/example-4: zoom lens, 12 elements, 4.76 to 13.6 mm. Optiland 0.7.1.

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
    1: (4.76, 4.0, 1.2138, 6.5459, 5.7301, 4.8182, 0.599935),
    2: (10.895, 4.0, 5.8763, 1.8835, 2.2438, 8.3044, 0.598219),
    3: (13.6, 4.0, 6.7098, 1.05, 1.1, 9.4483, 0.597187),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-5.023, 7.0504e-05, -1.2539e-06, 1.4715e-08, -1.3631e-10),
    10: (-10.0, 2.2831e-03, -1.0263e-04, 4.6258e-06, -1.9824e-08),
    14: (-0.6949, 1.192e-04, 1.9083e-05, 5.5497e-07, 4.4974e-09),
    21: (2.0851, 7.3914e-04, 4.7542e-06, 7.2955e-07, -3.1537e-08),
}  # fmt: skip


def rows(d8, d13, d19, d24, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (20.0659, 0.8, (1.94594, 17.98)),  # 1
        (9.4663, 1.74, None),
        (19.9098, 0.8, (1.94594, 17.98)),
        (11.8056, 1.95, None),
        (INF, 10.0, (1.883, 40.76)),  # 5
        (INF, 0.3, None),
        (16.0291, 2.57, (1.77377, 47.17)),
        (-17.9853, d8, None),
        (61.2821, 0.8, (1.85135, 40.1)),
        (8.0895, 1.27, None),  # 10
        (-11.8561, 0.8, (1.816, 46.62)),
        (8.4147, 1.31, (1.94594, 17.98)),
        (737.0197, d13, None),
        (6.1454, 1.49, (1.58913, 61.25)),
        (-27.6421, 0.5, None),  # 15
        (INF, 0.5, None),  # 16: stop
        (14.0938, 1.85, (1.6516, 58.55)),
        (-4.0061, 0.8, (1.83481, 42.71)),
        (8.7909, d19, None),
        (10.9036, 2.12, (1.60602, 57.44)),  # 20
        (-10.607, 0.2, None),
        (5.5336, 2.05, (1.497, 81.54)),
        (34.8603, 0.8, (1.92286, 20.88)),
        (5.2528, d24, None),
        (INF, 0.55, (1.54437, 70.51)),  # 25
        (INF, 0.4, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7911706B2/example-4")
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
