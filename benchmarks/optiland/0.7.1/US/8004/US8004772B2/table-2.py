"""US8004772B2/table-2: zoom lens, 8 elements, 4.207 to 21.123 mm, f/2.91 to 6.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d19
    1: (4.2071, 2.90782, 46.1595, 14.376, 1.7728, 3.8761, 0.421411),
    2: (10.2045, 5.0238, None, 4.3, 9.7004, 2.8581, 0.379865),
    3: (21.1228, 6.11771, None, 0.2, 21.4167, 2.6724, 0.407516),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.0066e-06, 1.42786e-06, -2.21841e-08, 4.62309e-11, 0.0, 0.0),
    2: (-1.50376, 9.16971e-04, 9.94477e-06, -3.6957e-06, 2.88772e-07, -9.37503e-09, 1.08167e-10),
    3: (0.0, 1.33735e-04, 8.26828e-06, -2.36263e-06, 1.72041e-07, -5.39358e-09, 6.14991e-11),
    5: (0.0, -7.21745e-04, -2.78703e-06, -1.01123e-05, 2.41573e-06, -3.1827e-07, 1.76444e-08),
    14: (0.0, 3.84582e-04, -4.88167e-05, 2.35198e-06, 4.74331e-08, -3.53285e-09, 0.0),
    15: (0.0, 5.69667e-04, -3.94e-05, 1.79407e-06, 3.36301e-08, -2.29056e-09, 0.0),
}  # fmt: skip


def rows(d4, d13, d15, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (188.923, 1.06, (1.85976, 40.6)),  # 1
        (5.445, 1.732, None),
        (9.226, 1.98, (1.99537, 20.7)),
        (17.36, d4, None),
        (4.949, 1.559, (1.80434, 40.8)),  # 5
        (117.925, 0.153, None),
        (13.152, 1.05, (1.72916, 54.7)),
        (-21.475, 0.01, (1.56732, 42.8)),
        (-21.475, 0.4, (1.76182, 26.6)),
        (3.748, 0.583, None),  # 10
        (22.339, 1.015, (1.6968, 55.5)),
        (-19.41, 0.4, None),
        (INF, d13, None),  # 13: stop
        (-116.084, 1.407, (1.68863, 52.8)),
        (-12.096, d15, None),  # 15
        (INF, 0.28, (1.5168, 64.2)),
        (INF, 0.5, None),
        (INF, 0.5, (1.5168, 64.2)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004772B2/table-2")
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
