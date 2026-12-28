"""US11156811B2/example-6: zoom lens, 21 elements, 29.24 to 180 mm, f/4 to 7.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d29, d32, d35
    1: (29.24, 4.0, 33.02, 0.75, 45.62, 1.58, 17.2, 24.16),
    2: (75.66, 5.6, 15.96, 23.41, 16.35, 4.94, 7.3, 64.25),
    3: (180.0, 7.1, 6.85, 58.25, 2.35, 6.38, 10.64, 67.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    25: (0.0, -3.59578e-06, 1.91992e-08, -1.52359e-10, 1.52529e-12, -3.30375e-15),
    26: (0.0, 9.68797e-06, 2.15863e-08, 3.33224e-12, 3.37236e-14, 2.13975e-15),
}  # fmt: skip


def rows(d5, d12, d29, d32, d35):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (90.867, 2.0, (1.71736, 29.5)),  # 1
        (62.763, 8.37, (1.497, 81.5)),
        (467.133, 0.15, None),
        (86.446, 5.63, (1.497, 81.5)),
        (424.221, d5, None),  # 5
        (144.563, 1.5, (2.001, 29.1)),
        (24.7, 9.62, None),
        (-65.187, 1.4, (1.53775, 74.7)),
        (30.87, 6.2, (1.89286, 20.4)),
        (1140.221, 5.68, None),  # 10
        (-30.415, 1.41, (1.834, 37.2)),
        (-45.389, d12, None),
        (INF, 0.4, None),  # 13: stop
        (34.405, 3.42, (1.65412, 39.7)),
        (-520.001, 2.7, None),  # 15
        (25.984, 5.01, (1.64769, 33.8)),
        (-224.877, 1.0, (1.95375, 32.3)),
        (24.176, 1.7, None),
        (36.975, 1.35, (1.95375, 32.3)),
        (20.024, 3.98, (1.6935, 50.8)),  # 20
        (-191.7, 1.8, None),
        (-41.708, 2.65, (1.834, 37.2)),
        (-20.186, 1.0, (1.74951, 35.3)),
        (74.292, 5.84, None),
        (74.841, 4.0, (1.58313, 59.4)),  # 25
        (-48.467, 5.06, None),
        (47.804, 1.5, (1.90366, 31.3)),
        (32.62, 8.25, (1.497, 81.5)),
        (-29.76, d29, None),
        (1233.213, 1.35, (1.91082, 35.3)),  # 30
        (21.631, 3.44, (1.85478, 24.8)),
        (49.918, d32, None),
        (-45.11, 1.5, (1.7859, 44.2)),
        (39.91, 7.77, (1.91082, 35.3)),
        (-105.846, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11156811B2/example-6")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
