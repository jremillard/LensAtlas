"""US11846763B2/example-5: zoom lens, 26 elements, 30.5 to 585.58 mm, f/4 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d6, d17, d23, d26, d31, d34, d39, d42, d45
    1: (30.5, 4.0, 35.35, 1.2, 82.16, 5.5, 13.49, 2.28, 21.2, 5.14, 3.82, 32.71),
    2: (300.82, 6.76, 4.11, 121.18, 8.59, 14.07, 4.92, 5.17, 21.2, 20.71, 8.56, 75.95),
    3: (585.58, 8.0, 2.12, 140.76, 2.79, 16.99, 2.0, 4.43, 61.71, 7.87, 16.02, 94.93),
}

ASPHERES = {  # surface: K, A4, A6, A8
    21: (0.0, -1.50048e-07, 2.39227e-10, 1.03096e-12),
}  # fmt: skip


def rows(d6, d17, d23, d26, d31, d34, d39, d42, d45):
    """Surfaces 1 to 47: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 1.8, None),  # 1
        (223.328, 4.0, (1.8061, 33.3)),
        (132.423, 11.89, (1.497, 81.5)),
        (-1247.019, 0.2, None),
        (122.522, 8.19, (1.497, 81.5)),  # 5
        (499.314, d6, None),
        (187.138, 2.4, (1.8919, 37.1)),
        (27.309, 10.6, None),
        (-142.381, 2.0, (1.8919, 37.1)),
        (124.731, 0.2, None),  # 10
        (58.038, 9.59, (1.84666, 23.8)),
        (-55.64, 0.7, None),
        (-50.906, 2.01, (1.8919, 37.1)),
        (119.208, 0.2, None),
        (67.622, 6.01, (1.72825, 28.5)),  # 15
        (-107.389, 2.01, (1.90366, 31.3)),
        (249.755, d17, None),
        (INF, 1.5, None),  # 18: stop
        (48.129, 4.04, (1.78472, 25.7)),
        (-1118.112, 0.2, None),  # 20
        (26.402, 5.86, (1.497, 81.5)),
        (785.851, 2.38, (1.85478, 24.8)),
        (26.82, d23, None),
        (-98.798, 3.83, (1.60738, 56.8)),
        (-28.13, 1.3, (1.59522, 67.7)),  # 25
        (282.952, d26, None),
        (105.994, 3.98, (1.72, 46)),
        (-68.403, 0.2, None),
        (51.096, 6.32, (1.59522, 67.7)),
        (-37.214, 1.5, (1.90366, 31.3)),  # 30
        (-155.337, d31, None),
        (-98.441, 4.86, (1.84666, 23.8)),
        (-21.653, 1.3, (1.8061, 33.3)),
        (76.5, d34, None),
        (97.831, 1.6, (1.80518, 25.4)),  # 35
        (51.214, 4.96, (1.53172, 48.8)),
        (-202.579, 0.2, None),
        (95.176, 3.5, (1.51633, 64.1)),
        (-244.547, d39, None),
        (912.738, 1.6, (1.90366, 31.3)),  # 40
        (42.335, 1.77, (1.74077, 27.8)),
        (48.385, d42, None),
        (128.54, 1.6, (1.53775, 74.7)),
        (42.172, 5.08, (1.74077, 27.8)),
        (444.091, d45, None),  # 45
        (INF, 2.0, (1.51633, 64.1)),
        (INF, 1.13, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11846763B2/example-5")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 45, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[44:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
