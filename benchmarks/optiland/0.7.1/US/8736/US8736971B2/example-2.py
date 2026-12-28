"""US8736971B2/example-2: zoom lens, 21 elements, 24.7 to 68.25 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d5, d16, d25, d28, d35
    1: (24.7, 2.91, 41.22, 3.21, 17.09, 0.69, 9.31, 38.42),
    2: (34.91, 2.91, 31.79, 15.77, 9.94, 4.3, 5.71, 42.01),
    3: (68.25, 2.91, 17.59, 40.6, 1.05, 9.08, 0.92, 53.09),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.30747e-05, -7.43299e-09, -7.41602e-12, 7.77842e-14),
    23: (0.0, -6.87604e-06, 2.24848e-09, -1.10262e-11, 7.00033e-14),
    28: (0.0, -1.07649e-06, 2.92429e-10, -8.1172e-12, 3.01831e-14),
    34: (0.0, -5.49366e-06, -2.75698e-09, -8.44615e-12, -6.02441e-15),
}  # fmt: skip


def rows(d5, d16, d25, d28, d35):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (214.31, 2.0, (1.84666, 23.9)),  # 1
        (85.357, 8.6, (1.7725, 49.6)),
        (334.696, 0.15, None),
        (58.434, 6.96, (1.804, 46.6)),
        (104.363, d5, None),  # 5
        (84.749, 0.05, (1.52421, 51.4)),
        (59.53, 1.5, (1.883, 40.8)),
        (16.668, 8.28, None),
        (-46.739, 1.2, (1.59282, 68.6)),
        (29.584, 3.77, (1.83481, 42.7)),  # 10
        (41.274, 0.23, None),
        (36.615, 4.88, (1.51742, 52.4)),
        (-54.495, 3.07, None),
        (-20.885, 1.2, (1.51742, 52.4)),
        (113.075, 2.54, (1.84666, 23.9)),  # 15
        (-81.636, d16, None),
        (INF, 0.25, None),  # 17: stop
        (31.551, 3.98, (1.497, 81.5)),
        (146.999, 0.15, None),
        (34.745, 1.6, (1.834, 37.2)),  # 20
        (18.906, 10.75, (1.497, 81.5)),
        (-118.586, 0.15, None),
        (91.061, 6.41, (1.7725, 49.6)),
        (-29.797, 1.5, (1.834, 37.2)),
        (-68.933, d25, None),  # 25
        (-89.645, 3.95, (1.80809, 22.8)),
        (-24.421, 1.2, (1.816, 46.6)),
        (61.98, d28, None),
        (51.86, 6.41, (1.5924, 68.3)),
        (-42.592, 0.15, None),  # 30
        (134.5, 4.86, (1.497, 81.5)),
        (-41.347, 1.5, (1.84666, 23.9)),
        (58.026, 2.31, None),
        (191.875, 2.31, (1.85006, 40.2)),
        (-126.942, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8736971B2/example-2")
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
