"""US10295805B2/table-1: zoom lens, 16 elements, 11.25 to 17.7 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d10, d17, d21, d28
    1: (11.25, 2.8, 52.6, 12.448, 4.429, 10.392, 38.140406),
    2: (14.0, 2.8, 45.3, 7.614, 11.146, 5.652, 42.127032),
    3: (17.7, 2.8, 38.4, 3.125, 16.949, 1.162, 48.877342),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-11.636, 4.186e-05, -1.186e-07, 3.434e-10, -5.617e-13, 4.229e-16),
    5: (0.055, 7.196e-05, -3.796e-07, 1.912e-09, -8.408e-12, 0.0),
    27: (0.0, -9.87e-05, -3.859e-07, 1.285e-09, 6.79e-12, 2.725e-14),
    28: (2.202, -6.747e-05, -3.336e-07, 2.692e-09, -5.199e-12, 4.675e-14),
}  # fmt: skip


def rows(d10, d17, d21, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (272.344, 2.8, (1.6935, 53.2)),  # 1
        (26.784, 6.553, None),
        (125.855, 1.746, (1.78, 50.9)),
        (22.068, 0.2, (1.52972, 42.7)),
        (24.792, 8.1, None),  # 5
        (-35.314, 1.968, (1.81, 37.2)),
        (248.89, 1.512, None),
        (58.206, 8.505, (1.54732, 46)),
        (-13.791, 1.919, (1.85, 44)),
        (-35.848, d10, None),  # 10
        (93.549, 4.713, (1.56732, 42.8)),
        (-17.723, 1.3, (1.816, 46.6)),
        (-45.971, 0.2, None),
        (73.588, 2.38, (1.56406, 46.3)),
        (-181.972, 2.484, None),  # 15
        (-211.824, 2.315, (1.497, 81.6)),
        (-46.263, d17, None),
        (INF, 2.508, None),  # 18: stop
        (-40.99, 1.35, (1.804, 46.6)),
        (24.622, 3.39, (1.84666, 23.8)),  # 20
        (16468.03, d21, None),
        (22.432, 5.634, (1.43875, 95)),
        (-35.188, 0.467, None),
        (-64.205, 1.35, (1.84666, 23.8)),
        (37.567, 5.468, (1.497, 81.6)),  # 25
        (-28.517, 0.15, None),
        (-199.129, 2.0, (1.51633, 64.1)),
        (-62.238, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10295805B2/table-1")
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
