"""US10216072B2/example-3: zoom lens, 18 elements, 22.71 to 39.97 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 2050.0
STOP = 18

POSITIONS = {  # focal length, F-number, d10, d12, d15, d17, d18, d22, d28, d32
    1: (22.71, 2.4, 48.28, 1.5, 2.99, 38.79, 2.91, 13.02, 0.5, 2.0),
    2: (39.97, 2.4, 3.6, 33.91, 13.04, 2.96, 13.32, 0.5, 25.7, 16.96),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 5.62775e-06, -3.46421e-09, 5.04723e-12, -6.63877e-15, 8.32186e-18, -6.4123e-21, 2.40865e-24),
    3: (0.0, -3.87324e-06, 1.90376e-10, 7.15252e-13, -1.37458e-15, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d10, d12, d15, d17, d18, d22, d28, d32):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (155.38, 2.45, (1.516, 64.14)),  # 1
        (38.11, 9.36, None),
        (71.96, 2.4, (1.773, 49.6)),
        (42.69, 9.24, None),
        (-331.77, 2.0, (1.497, 81.54)),  # 5
        (89.77, 13.26, None),
        (-46.7, 3.0, (1.497, 81.54)),
        (-298.55, 3.79, None),
        (423.34, 8.33, (1.694, 50.81)),
        (-59.29, d10, None),  # 10
        (78.23, 5.78, (1.678, 55.34)),
        (-462.24, d12, None),
        (48.97, 6.6, (1.717, 29.52)),
        (-89.87, 1.9, (1.805, 25.46)),
        (67.11, d15, None),  # 15
        (161.42, 1.8, (1.717, 47.93)),
        (42.26, d17, None),
        (INF, d18, None),  # 18: stop
        (-44.03, 1.8, (1.606, 43.71)),
        (-131.54, 1.0, None),  # 20
        (183.3, 4.15, (1.808, 22.76)),
        (-66.3, d22, None),
        (-499.69, 1.8, (1.855, 24.8)),
        (58.38, 5.41, (1.516, 64.14)),
        (-83.92, 0.75, None),  # 25
        (-569.37, 5.84, (1.607, 56.82)),
        (-32.52, 1.93, (1.855, 24.8)),
        (-135.34, d28, None),
        (142.74, 9.56, (1.439, 94.66)),
        (-46.02, 2.0, None),  # 30
        (-45.83, 2.3, (1.673, 38.15)),
        (-63.5, d32, None),
        (81.22, 3.56, (1.946, 18)),
        (203.31, 4.5, None),
        (INF, 38.7, (1.516, 64)),  # 35
        (INF, 19.5, (1.841, 25)),
        (INF, 11.42, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US10216072B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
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
    lens = build(table, focal / f_number, distance=OBJECT_DISTANCE)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 34, the last one with power.
    out[f"bf_{position}"] = paraxial_focus(build(table, focal / f_number)) + (
        sum(thickness for _, thickness, _ in table[33:-1])
    )
print(json.dumps(out))
