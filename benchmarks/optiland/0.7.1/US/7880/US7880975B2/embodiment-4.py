"""US7880975B2/embodiment-4: zoom lens, 13 elements, 4.97 to 126 mm, f/2.51 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d18, d22, d25
    1: (4.97, 2.51, 37.63, 0.92, 20.68, 10.02, 4.51, 6.22, 1.0),
    2: (12.78, 3.51, 16.68, 11.67, 13.71, 2.41, 8.04, 8.15, 2.28),
    3: (126.0, 5.6, 1.74, 28.86, 0.47, 0.5, 24.6, 1.0, 0.32),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0752034, -1.16875e-06, -2.05357e-09, 9.48576e-13, -4.90152e-15),
    6: (132.531, -8.38834e-05, 7.62158e-06, -1.18917e-07, 6.9366e-10),
    7: (0.823986, -3.05144e-04, 3.29599e-06, 2.27809e-07, -6.48283e-09),
    14: (-1.18873, 2.41591e-04, 1.8587e-06, -3.24702e-08, -1.94938e-09),
    16: (-196.842, 3.03909e-04, -1.26447e-05, 6.04723e-07, -1.56082e-09),
    20: (1.52007, -1.35608e-06, -6.49901e-07, 2.67182e-08, -1.23379e-10),
}  # fmt: skip


def rows(d5, d11, d13, d18, d22, d25):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (57.784, 1.7, (1.84666, 23.9)),  # 1
        (37.001, 5.84, (1.43875, 95)),
        (-388.123, 0.1, None),
        (29.876, 4.92, (1.618, 63.3)),
        (233.561, d5, None),  # 5
        (-98.433, 1.0, (2.0033, 28.3)),
        (9.31, 3.59, None),
        (-17.835, 0.9, (1.62041, 60.3)),
        (13.531, 0.0, None),
        (13.531, 1.91, (1.92286, 18.9)),  # 10
        (-134.564, d11, None),
        (INF, 0.45, None),  # 12: stop
        (INF, d13, None),
        (7.377, 3.5, (1.801, 35)),
        (413.99, 0.7, None),  # 15
        (41.627, 0.6, (2.0033, 28.3)),
        (4.613, 2.9, (1.497, 81.5)),
        (INF, d18, None),
        (INF, 0.0, None),
        (22.498, 1.98, (1.83481, 42.7)),  # 20
        (-13.537, 0.5, (1.84666, 23.9)),
        (-51.406, d22, None),
        (-26.164, 0.36, (1.6223, 53.2)),
        (41.529, 1.0, (1.84666, 23.8)),
        (-73.346, d25, None),  # 25
        (INF, 0.75, (1.51633, 64.1)),
        (INF, 1.64, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7880975B2/embodiment-4")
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
