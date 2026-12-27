"""US10663842B2/table-2: zoom lens, 18 elements, 22.75 to 39.95 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, d10, d12, d15, d17, d22, d28, d32; F/4 is assumed, no result depends on it
    1: (22.75, 4.0, 30.41, 3.64, 3.62, 41.54, 5.55, 6.87, 7.92),
    2: (39.95, 4.0, 6.69, 19.9, 15.27, 5.89, 2.0, 19.05, 30.74),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 5.46215e-06, -4.32383e-09, 5.42399e-12, -6.22502e-15, 5.42675e-18, -2.81161e-21, 6.35823e-25),
    3: (0.0, -3.84084e-06, 1.14932e-09, -4.29521e-13, -6.27667e-17, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d10, d12, d15, d17, d22, d28, d32):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (823.76, 3.0, (1.516, 64.1)),  # 1
        (64.3, 10.44, None),
        (55.96, 3.0, (1.773, 49.6)),
        (34.3, 14.14, None),
        (-231.38, 2.1, (1.497, 81.5)),  # 5
        (76.89, 8.98, None),
        (-41.34, 2.0, (1.497, 81.5)),
        (-1088.75, 2.0, None),
        (453.13, 6.49, (1.694, 50.8)),
        (-61.85, d10, None),  # 10
        (84.82, 5.13, (1.678, 55.3)),
        (-180.02, d12, None),
        (68.91, 5.64, (1.717, 29.5)),
        (-106.51, 1.82, (1.805, 25.5)),
        (382.04, d15, None),  # 15
        (-437.78, 1.6, (1.717, 47.9)),
        (52.09, d17, None),  # 17: stop
        (INF, 7.22, None),
        (-35.0, 1.6, (1.606, 43.7)),
        (-207.39, 0.75, None),  # 20
        (103.61, 5.57, (1.808, 22.8)),
        (-64.92, d22, None),
        (-209.02, 1.8, (1.855, 24.8)),
        (59.0, 7.54, (1.516, 64.1)),
        (-59.0, 1.0, None),  # 25
        (-508.97, 8.56, (1.607, 56.8)),
        (-28.99, 2.0, (1.855, 24.8)),
        (-85.44, d28, None),
        (154.13, 9.15, (1.439, 94.7)),
        (-43.07, 2.0, None),  # 30
        (-42.27, 2.1, (1.673, 38.2)),
        (-79.35, d32, None),
        (80.48, 4.81, (1.946, 18)),
        (239.65, 4.5, None),
        (INF, 38.7, (1.516, 64)),  # 35
        (INF, 19.5, (1.841, 25)),
        (INF, 9.76, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10663842B2/table-2")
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
    # From surface 34, the last one with power.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(thickness for _, thickness, _ in table[33:-1])
    )
print(json.dumps(out))
