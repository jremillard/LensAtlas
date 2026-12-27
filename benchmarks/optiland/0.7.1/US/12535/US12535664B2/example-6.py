"""US12535664B2/example-6: zoom lens, 26 elements, 24.71 to 116.38 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, d10, d17, d26, d36, d38, d40, d45
    1: (24.71, 2.9, 0.8, 50.25, 22.69, 2.84, 8.7, 6.18, 11.38),
    2: (53.66, 2.9, 20.19, 24.76, 12.57, 1.19, 6.18, 10.33, 27.62),
    3: (116.38, 2.9, 40.99, 2.98, 1.36, 1.19, 3.68, 29.64, 23.01),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    24: (0.0, 3.02503e-06, 3.0423e-10, 3.19935e-13, 0.0),
    34: (0.0, -7.45028e-06, -3.06797e-09, 1.7507e-12, 0.0),
    39: (0.0, 1.28377e-06, 3.88604e-09, -1.88119e-13, -6.12251e-15),
}  # fmt: skip


def rows(d10, d17, d26, d36, d38, d40, d45):
    """Surfaces 1 to 45: radius, thickness, (index, Abbe number)."""
    return [
        (-145.889, 1.5, (1.804, 46.5)),  # 1
        (119.213, 2.83, None),
        (253.04, 1.8, (1.90043, 37.4)),
        (99.211, 10.81, (1.59522, 67.7)),
        (-178.53, 0.15, None),  # 5
        (173.08, 5.74, (1.72916, 54.7)),
        (-394.348, 2.0, (2.00069, 25.5)),
        (-422.661, 0.15, None),
        (95.066, 7.91, (1.72916, 54.7)),
        (-254.672, d10, None),  # 10
        (32331.499, 1.2, (1.804, 46.5)),
        (30.515, 6.54, None),
        (-299.616, 1.0, (1.53775, 74.7)),
        (90.027, 2.78, None),
        (-141.186, 1.0, (1.43875, 94.7)),  # 15
        (39.551, 4.13, (1.85025, 30.1)),
        (177.556, d17, None),
        (INF, 1.0, None),  # 18: stop
        (68.706, 3.23, (1.84666, 23.8)),
        (644.861, 0.6, None),  # 20
        (57.756, 1.2, (2.001, 29.1)),
        (35.487, 8.08, (1.51742, 52.4)),
        (-76.532, 3.14, None),
        (-44.193, 0.05, (1.59022, 30.1)),
        (-46.651, 1.2, (1.618, 63.4)),  # 25
        (629.006, d26, None),
        (388.004, 8.23, (1.497, 81.5)),
        (-28.092, 1.19, (1.834, 37.2)),
        (-820.088, 0.15, None),
        (47.74, 7.55, (1.497, 81.5)),  # 30
        (-108.833, 0.15, None),
        (44.919, 10.21, (1.43875, 94.7)),
        (-90.77, 0.16, None),
        (93.341, 2.4, (1.854, 40.4)),
        (38.885, 9.13, (1.618, 63.4)),  # 35
        (-68.796, d36, None),
        (164.339, 1.2, (1.7725, 49.6)),
        (28.327, d38, None),
        (41.956, 3.18, (1.58913, 61.1)),
        (55.503, d40, None),  # 40
        (162.671, 7.26, (1.8081, 22.8)),
        (-34.956, 1.5, (1.497, 81.5)),
        (174.387, 6.54, None),
        (-35.777, 1.5, (1.92286, 20.9)),
        (-106.777, d45, None),  # 45
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12535664B2/example-6")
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
