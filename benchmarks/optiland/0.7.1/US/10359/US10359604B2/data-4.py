"""US10359604B2/data-4: zoom lens, 22 elements, 19 to 90 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 23

POSITIONS = {  # focal length, F-number, d15, d22, d27, d33, d36, d41
    1: (19.0, 4.0, 1.29, 33.5, 33.31, 3.05, 16.47, 50.07),
    2: (40.0, 4.0, 18.48, 16.31, 16.33, 20.02, 11.53, 55.01),
    3: (90.0, 4.0, 33.0, 1.79, 1.99, 34.37, 3.44, 63.1),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (184.103, 8.01954e-07, 1.29473e-10, -7.12351e-13),
    16: (0.0, 3.68316e-06, -7.99608e-09, 1.16764e-11),
    24: (0.0, -4.20838e-06, 5.01929e-09, -8.16027e-12),
}  # fmt: skip


def rows(d15, d22, d27, d33, d36, d41):
    """Surfaces 1 to 41: radius, thickness, (index, Abbe number)."""
    return [
        (426.779, 2.43, (1.7725, 49.6)),  # 1
        (32.659, 10.9, None),
        (-128.794, 1.78, (1.79952, 42.2)),
        (97.121, 0.2, None),
        (59.035, 3.98, (1.89286, 20.4)),  # 5
        (120.032, 2.02, None),
        (119.776, 5.73, (1.59522, 67.7)),
        (-100.607, 0.2, None),
        (76.975, 1.7, (1.85478, 24.8)),
        (35.889, 6.69, (1.497, 81.5)),  # 10
        (-946.133, 3.1, None),
        (146.999, 4.37, (1.59522, 67.7)),
        (-285.422, 0.16, None),
        (74.293, 5.12, (1.76385, 48.5)),
        (-185.19, d15, None),  # 15
        (-127.842, 1.13, (1.883, 40.8)),
        (28.209, 4.93, None),
        (-44.599, 0.97, (1.59522, 67.7)),
        (42.009, 3.49, (1.85478, 24.8)),
        (-118.587, 2.0, None),  # 20
        (-57.65, 0.97, (1.59522, 67.7)),
        (-139.754, d22, None),
        (INF, 1.58, None),  # 23: stop
        (50.884, 3.19, (1.51633, 64.1)),
        (244.758, 0.9, None),  # 25
        (257.485, 2.49, (1.48749, 70.2)),
        (-450.0, d27, None),
        (835.706, 3.14, (1.497, 81.5)),
        (-85.687, 0.16, None),
        (59.011, 1.34, (2.001, 29.1)),  # 30
        (37.123, 0.45, None),
        (35.905, 6.75, (1.497, 81.5)),
        (-154.928, d33, None),
        (-388.266, 5.16, (2.10205, 16.8)),
        (-71.093, 1.3, (2.0033, 28.3)),  # 35
        (178.787, d36, None),
        (495.951, 4.64, (1.58913, 61.1)),
        (-50.652, 0.16, None),
        (105.96, 8.75, (1.497, 81.5)),
        (-33.613, 1.52, (2.001, 29.1)),  # 40
        (-148.343, d41, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10359604B2/data-4")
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
