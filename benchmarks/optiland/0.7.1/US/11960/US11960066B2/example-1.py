"""US11960066B2/example-1: zoom lens, 17 elements, 16.5 to 53.81 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d12, d23, d28, d30
    1: (16.5, 2.9, 42.26, 1.0, 14.42, 1.73, 3.14, 14.18),
    2: (27.55, 2.9, None, 10.82, 5.47, 2.88, 9.24, 12.29),
    3: (53.81, 2.9, None, 26.55, 1.17, 2.06, 21.03, 10.01),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    13: (0.0, -5.42417e-05, -3.1693e-07, 6.13967e-09, -6.00779e-11, 2.86581e-13, 0.0),
    14: (0.0, -3.8056e-05, -4.63751e-08, 1.22944e-09, 0.0, 0.0, 0.0),
    22: (0.0, -5.29719e-05, -2.59814e-07, 1.05461e-08, -2.66191e-10, 3.17312e-12, -1.46144e-14),
    23: (0.0, 3.28246e-05, -3.67629e-07, 1.07289e-08, -2.30132e-10, 2.56287e-12, -1.12454e-14),
}  # fmt: skip


def rows(d5, d12, d23, d28, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (141.907, 1.8, (1.84666, 23.8)),  # 1
        (65.733, 6.4, (1.61997, 63.9)),
        (375.431, 0.15, None),
        (49.725, 6.89, (1.755, 52.3)),
        (195.174, d5, None),  # 5
        (59.541, 1.5, (1.91082, 35.3)),
        (13.279, 7.12, None),
        (-34.401, 1.0, (1.61997, 63.9)),
        (16.635, 4.95, (2.00069, 25.5)),
        (3167.419, 2.05, None),  # 10
        (-18.97, 1.0, (1.816, 46.6)),
        (-27.118, d12, None),
        (63.703, 2.89, (1.68948, 31)),
        (-99.524, 1.99, None),
        (INF, 1.6, None),  # 15: stop
        (34.995, 1.0, (1.92286, 18.9)),
        (22.173, 5.92, (1.497, 81.5)),
        (-27.379, 0.5, None),
        (29.006, 3.98, (1.497, 81.5)),
        (-51.3, 0.8, (1.79952, 42.2)),  # 20
        (17.375, 1.25, None),
        (15.325, 6.22, (1.61881, 63.9)),
        (-19.673, d23, None),
        (-2180.198, 0.8, (1.618, 63.4)),
        (13.874, 1.79, None),  # 25
        (110.502, 0.81, (1.53172, 48.8)),
        (12.881, 3.31, (1.6968, 55.5)),
        (35.478, d28, None),
        (-63.517, 3.37, (1.91082, 35.3)),
        (-29.61, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11960066B2/example-1")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
