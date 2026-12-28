"""US10216072B2/example-2: zoom lens, 18 elements, 22.75 to 39.95 mm, f/2.1 to 2.4. Optiland 0.7.1.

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

POSITIONS = {  # focal length, F-number, d10, d12, d15, d17, d22, d28, d32
    1: (22.75, 2.1, 29.57, 2.74, 3.82, 42.51, 5.46, 7.0, 8.25),
    2: (39.95, 2.4, 6.71, 19.29, 15.2, 5.9, 2.0, 18.81, 31.44),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 5.50043e-06, -4.30592e-09, 5.6026e-12, -6.3866e-15, 5.58265e-18, -2.90423e-21, 6.72507e-25),
    3: (0.0, -3.76733e-06, 1.00492e-09, -5.47304e-13, -2.42846e-16, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d10, d12, d15, d17, d22, d28, d32):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (270.0, 3.0, (1.516, 64.1)),  # 1
        (55.1, 9.15, None),
        (47.76, 3.0, (1.773, 49.6)),
        (32.52, 15.12, None),
        (-165.03, 2.1, (1.497, 81.5)),  # 5
        (85.07, 9.92, None),
        (-43.38, 2.0, (1.497, 81.5)),
        (410.26, 2.0, None),
        (295.69, 6.57, (1.694, 50.8)),
        (-65.07, d10, None),  # 10
        (90.37, 5.27, (1.678, 55.3)),
        (-149.07, d12, None),
        (65.54, 5.78, (1.717, 29.5)),
        (-105.92, 1.82, (1.805, 25.5)),
        (265.23, d15, None),  # 15
        (-535.15, 1.6, (1.717, 47.9)),
        (51.25, d17, None),
        (INF, 7.21, None),  # 18: stop
        (-34.79, 1.6, (1.606, 43.7)),
        (-207.38, 0.75, None),  # 20
        (109.65, 5.47, (1.808, 22.8)),
        (-64.52, d22, None),
        (-318.9, 1.8, (1.855, 24.8)),
        (57.21, 7.66, (1.516, 64.1)),
        (-57.21, 1.02, None),  # 25
        (-230.21, 8.2, (1.607, 56.8)),
        (-28.77, 2.0, (1.855, 24.8)),
        (-83.44, d28, None),
        (131.5, 9.66, (1.439, 94.7)),
        (-44.09, 2.0, None),  # 30
        (-43.36, 2.1, (1.673, 38.2)),
        (-81.27, d32, None),
        (77.43, 3.82, (1.946, 18)),
        (210.39, 4.5, None),
        (INF, 38.7, (1.516, 64)),  # 35
        (INF, 19.5, (1.841, 25)),
        (INF, 9.86, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US10216072B2/example-2")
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
