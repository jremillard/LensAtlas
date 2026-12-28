"""US11921268B2/example-4: zoom lens, 21 elements, 20.7 to 48.99 mm, f/2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 28

POSITIONS = {  # focal length, F-number, half field, d15, d23, d25, d28
    1: (20.7, 2.22, 46.27, 1.0, 2.58, 25.32, 22.28),
    2: (29.75, 2.22, 36.03, 22.45, 7.88, 9.68, 11.17),
    3: (48.99, 2.22, 23.83, 43.9, 1.84, 2.79, 2.66),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.12899e-06, -1.0131e-09, 5.13195e-13, -1.62296e-16, 2.26583e-20),
    9: (0.0, -1.53479e-06, 2.96887e-10, -1.30537e-13, 3.73425e-17, 0.0),
    26: (0.0, -1.81563e-06, 9.59566e-11, -4.43813e-13, 0.0, 0.0),
}  # fmt: skip


def rows(d15, d23, d25, d28):
    """Surfaces 1 to 39: radius, thickness, (index, Abbe number)."""
    return [
        (297.054, 2.8, (1.83481, 42.7)),  # 1
        (37.584, 11.33, None),
        (76.25, 2.0, (1.83481, 42.7)),
        (45.503, 19.88, None),
        (-59.602, 1.7, (1.57099, 50.8)),  # 5
        (283.787, 0.84, None),
        (153.439, 9.17, (1.85478, 24.8)),
        (-159.484, 2.5, None),
        (101.767, 12.17, (1.53775, 74.7)),
        (-121.927, 4.65, None),  # 10
        (120.009, 2.0, (1.85478, 24.8)),
        (54.443, 14.97, (1.43875, 94.7)),
        (-380.52, 0.4, None),
        (127.432, 14.42, (1.497, 81.5)),
        (-74.384, d15, None),  # 15
        (71.787, 1.2, (1.6968, 55.5)),
        (26.336, 7.1, None),
        (-188.242, 1.0, (1.43875, 94.7)),
        (52.154, 0.2, None),
        (37.475, 3.86, (1.7847, 26.3)),  # 20
        (109.771, 5.05, None),
        (-43.462, 1.1, (1.755, 52.3)),
        (-1234.483, d23, None),
        (367.271, 3.4, (1.51823, 58.9)),
        (-230.193, d25, None),  # 25
        (79.489, 4.76, (1.58313, 59.4)),
        (-136.12, 0.3, None),
        (INF, d28, None),  # 28: stop
        (41.345, 6.74, (1.497, 81.5)),
        (-214.061, 0.2, None),  # 30
        (69.823, 1.1, (2.001, 29.1)),
        (26.443, 9.15, (1.51823, 58.9)),
        (-469.207, 16.84, None),
        (44.436, 7.69, (1.92286, 18.9)),
        (-48.833, 1.1, (1.85478, 24.8)),  # 35
        (31.278, 7.04, None),
        (48.108, 10.04, (1.43875, 94.7)),
        (-28.973, 1.1, (2.00272, 19.3)),
        (-109.501, 25.05, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11921268B2/example-4")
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
