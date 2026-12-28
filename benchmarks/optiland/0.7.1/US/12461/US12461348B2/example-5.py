"""US12461348B2/example-5: zoom lens, 16 elements, 10.3 to 19.6 mm, f/4.08 to 4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d9, d10, d12, d14, d27, d29
    1: (10.3, 4.08, 61.86, 24.5, 2.1, 3.35, 2.03, 8.66, 14.75),
    2: (16.0, 4.08, 53.52, 7.84, 2.82, 3.32, 1.34, 9.29, 21.84),
    3: (19.6, 4.12, 47.83, 2.1, 3.4, 3.17, 0.91, 9.68, 26.22),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -7.44158e-06, 2.17599e-08, -4.81867e-11, 6.22617e-14, -4.40517e-17, 1.1969e-20),
    2: (-0.872295, 5.42531e-07, 9.78315e-09, 1.72802e-10, -9.18661e-13, 2.12915e-15, -1.99953e-18),
    22: (0.0, 3.62847e-05, -2.63477e-07, 1.92638e-09, -6.70834e-11, 4.52971e-13, 0.0),
    28: (0.0, 1.17855e-04, -1.63605e-06, 9.0068e-09, -6.51152e-11, 3.38027e-13, 0.0),
    29: (0.0, 1.30738e-04, -1.32589e-06, 4.36587e-09, -2.34452e-12, 1.29797e-14, 0.0),
}  # fmt: skip


def rows(d9, d10, d12, d14, d27, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (36.363, 1.6, (1.7645, 49.1)),  # 1
        (15.487, 6.54, None),
        (27.28, 1.0, (2.0509, 26.9)),
        (18.536, 6.7, None),
        (32.793, 1.0, (1.497, 81.5)),  # 5
        (17.362, 10.47, None),
        (-34.26, 0.8, (1.43875, 94.7)),
        (34.586, 3.94, (1.90525, 35)),
        (-201.854, d9, None),
        (INF, d10, None),  # 10: stop
        (51.209, 1.5, (1.673, 38.3)),
        (-111.251, d12, None),
        (-61.646, 0.8, (2.001, 29.1)),
        (-204.214, d14, None),
        (19.146, 0.5, (2.0509, 26.9)),  # 15
        (10.112, 4.75, (1.8061, 40.7)),
        (152.402, 0.35, None),
        (-367.791, 0.5, (1.91082, 35.2)),
        (11.324, 2.84, (1.89286, 20.4)),
        (31.987, 0.1, None),  # 20
        (17.704, 4.27, (1.43875, 94.7)),
        (-54.171, 0.1, None),
        (18.96, 0.5, (2.0509, 26.9)),
        (11.5, 8.01, (1.43875, 94.7)),
        (-21.312, 0.49, None),  # 25
        (21.333, 1.0, (1.83481, 42.7)),
        (16.304, d27, None),
        (-24.186, 1.2, (1.854, 40.4)),
        (-41.948, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12461348B2/example-5")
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
