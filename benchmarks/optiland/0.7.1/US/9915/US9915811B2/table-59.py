"""US9915811B2/table-59: zoom lens, 17 elements, 28.7 to 43.87 mm, f/4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d9, d17, d24, d32
    1: (28.7, 4.6, 44.8, 22.758, 4.9, 26.474, 65.854216),
    2: (35.0, 4.6, 38.8, 14.335, 8.723, 15.558, 74.567258),
    3: (43.87, 4.6, 32.4, 7.301, 12.368, 5.816, 87.306077),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.715e-06, -1.463e-09, -5.046e-13, -3.263e-15),
    29: (0.0, -2.635e-06, 3.314e-10, -1.586e-13, 2.446e-14),
}  # fmt: skip


def rows(d9, d17, d24, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (62.732, 2.06, (1.79952, 42.2)),  # 1
        (27.2, 0.2, (1.52972, 42.7)),
        (22.431, 7.59, None),
        (44.393, 1.65, (1.816, 46.6)),
        (25.367, 13.4, None),  # 5
        (-86.316, 2.0, (1.6779, 55.3)),
        (53.947, 4.95, None),
        (55.435, 7.13, (1.6398, 34.5)),
        (-149.495, d9, None),
        (83.857, 3.2, (1.6727, 32.1)),  # 10
        (327.659, 1.1, None),
        (69.229, 2.29, (1.80518, 25.4)),
        (28.168, 7.59, (1.58144, 40.7)),
        (-184.84, 5.27, None),
        (84.318, 3.78, (1.497, 81.6)),  # 15
        (-141.779, 1.71, None),
        (INF, d17, None),  # 17: stop
        (-187.069, 1.5, (1.83481, 42.7)),
        (34.987, 4.61, (1.53172, 48.9)),
        (-76.198, 0.8, None),  # 20
        (-168.6, 1.5, (1.83481, 42.7)),
        (54.034, 0.97, None),
        (53.321, 2.43, (1.80518, 25.4)),
        (545.285, d24, None),
        (34.169, 5.59, (1.8, 29.9)),  # 25
        (INF, 1.5, (1.801, 35)),
        (22.167, 11.18, (1.497, 81.6)),
        (-70.031, 0.75, None),
        (-3178.15, 0.3, (1.52972, 42.7)),
        (-3178.15, 2.61, (1.834, 37.2)),  # 30
        (31.757, 8.18, (1.497, 81.6)),
        (-76.901, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9915811B2/table-59")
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
