"""US12645059B2/example-15: zoom lens, 13 elements, 16.479 to 34.358 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d7, d13, d17, d23
    1: (16.479, 4.1, 20.439, 3.169, 0.769, 5.275),
    2: (24.341, 4.1, 8.469, 3.93, 1.208, 13.659),
    3: (34.358, 4.1, 0.207, 4.37, 2.434, 22.556),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-3.3193313, 8.9466184e-05, -3.0675143e-07, 7.9447254e-10, -1.3537298e-12, 8.4385892e-16, 0.0, 0.0),
    4: (0.0211492, 9.0486992e-05, -2.1984043e-07, -2.3610291e-10, 2.3893106e-12, -7.3897328e-15, 0.0, 0.0),
    14: (0.0, -2.0719406e-04, -8.0199339e-08, -4.0180213e-09, 7.7739316e-11, -1.0479556e-12, 0.0, 0.0),
    15: (0.0, -1.4375882e-04, 2.6450066e-07, 3.4005309e-09, -3.7931594e-11, 1.020379e-13, 0.0, 0.0),
    20: (0.0, -2.5655499e-05, 3.5762973e-08, 3.5432722e-10, -3.7029071e-12, 2.6970794e-14, 1.7690716e-16, -1.7215765e-18),
    21: (0.0, 2.5115404e-06, -3.5910212e-08, 9.0081497e-11, 9.6926727e-13, -2.8707422e-15, 2.8210773e-16, -1.1677564e-18),
}  # fmt: skip


def rows(d7, d13, d17, d23):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (37.20509, 1.018, (1.99999, 19.62)),  # 1
        (18.55483, 3.081, None),
        (37.00124, 2.065, (2, 23.94)),
        (19.23063, 12.784, None),
        (-46.17336, 1.1, (1.49601, 72.01)),  # 5
        (30.86064, 4.42, (1.89286, 20.36)),
        (-363.89275, d7, None),
        (19.25526, 2.245, (1.99997, 21.34)),
        (34.7831, 3.762, None),
        (27.03042, 0.8, (1.86072, 26.16)),  # 10
        (10.60563, 5.16, (1.58168, 45.69)),
        (-55.23272, 1.0, None),
        (INF, d13, None),  # 13: stop
        (-119.78028, 2.0, (2.00178, 19.32)),
        (68.675, 0.05, None),  # 15
        (89.00224, 4.416, (1.497, 81.54)),
        (-12.70786, d17, None),
        (-23.58691, 0.9, (1.84262, 23.76)),
        (31.87209, 1.472, None),
        (31.87209, 5.0, (1.68893, 31.16)),  # 20
        (-19.19076, 4.789, None),
        (-177.46983, 1.0, (1.70966, 40.49)),
        (26.40011, d23, None),
        (-990.61209, 1.957, (1.92286, 18.9)),
        (-124.99445, 16.298, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12645059B2/example-15")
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
