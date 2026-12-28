"""US10295890B2/example-4: zoom lens, 18 elements, 22.77 to 40.08 mm, f/2.1 to 2.4. Optiland 0.7.1.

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
    1: (22.77, 2.1, 21.16, 2.5, 3.82, 45.65, 5.9, 5.85, 8.31),
    2: (40.08, 2.4, 0.74, 17.14, 16.0, 6.91, 2.0, 16.73, 31.29),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 5.12776e-06, -3.9773e-09, 5.40631e-12, -6.38862e-15, 5.55757e-18, -2.7971e-21, 6.12521e-25),
    3: (0.0, -3.6018e-06, 1.12759e-09, -6.39085e-13, -2.79119e-17, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d10, d12, d15, d17, d22, d28, d32):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (270.0, 3.0, (1.516, 64.1)),  # 1
        (65.71, 8.95, None),
        (51.69, 3.0, (1.773, 49.6)),
        (32.69, 19.44, None),
        (-137.73, 2.1, (1.497, 81.5)),  # 5
        (76.64, 10.15, None),
        (-41.61, 2.5, (1.497, 81.5)),
        (5364.3, 2.01, None),
        (551.53, 6.82, (1.694, 50.8)),
        (-59.65, d10, None),  # 10
        (83.38, 5.66, (1.678, 55.3)),
        (-158.45, d12, None),
        (62.98, 5.86, (1.717, 29.5)),
        (-116.65, 1.8, (1.805, 25.5)),
        (183.86, d15, None),  # 15
        (-1326.11, 1.6, (1.717, 47.9)),
        (49.68, d17, None),
        (INF, 7.2, None),  # 18: stop
        (-34.37, 1.6, (1.606, 43.7)),
        (-202.07, 0.75, None),  # 20
        (104.1, 5.52, (1.808, 22.8)),
        (-64.11, d22, None),
        (-178.62, 1.8, (1.855, 24.8)),
        (63.04, 7.28, (1.516, 64.1)),
        (-60.47, 1.0, None),  # 25
        (-1070.42, 8.82, (1.607, 56.8)),
        (-29.08, 2.0, (1.855, 24.8)),
        (-82.75, d28, None),
        (138.88, 9.8, (1.439, 94.7)),
        (-43.51, 2.0, None),  # 30
        (-42.67, 2.28, (1.673, 38.2)),
        (-83.96, d32, None),
        (82.59, 3.87, (1.946, 18)),
        (269.97, 4.5, None),
        (INF, 38.7, (1.516, 64)),  # 35
        (INF, 19.5, (1.841, 25)),
        (INF, 9.78, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US10295890B2/example-4")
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
