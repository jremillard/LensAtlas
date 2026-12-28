"""US9874733B2/embodiment-4: zoom lens, 12 elements, 18.61 to 53.35 mm, f/3.54 to 5.87. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d6, d8, d10, d16, d19, d23
    1: (18.61, 3.54, 36.28, 33.54, 4.71, 2.59, 2.6, 7.41, 35.08),
    2: (34.0, 4.56, 21.89, 10.75, 6.18, 1.12, 5.71, 4.3, 50.24),
    3: (53.35, 5.87, 14.36, 1.0, 6.87, 0.43, 8.45, 1.56, 69.67),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.362521, -1.47093e-05, 5.69429e-07, -6.5244e-09, 2.63608e-11, -3.21282e-14),
    4: (0.320136, -9.49699e-05, 2.15185e-06, -3.05065e-08, 1.73315e-10, -3.77321e-13),
    5: (0.0, -6.25809e-05, 1.83044e-06, -2.54929e-08, 1.59705e-10, -3.50033e-13),
    6: (0.0, -3.42857e-05, 6.55764e-07, -1.01352e-08, 7.10426e-11, -1.53571e-13),
    21: (0.0, 3.18801e-05, 1.14735e-07, -2.21204e-09, 3.68005e-11, -1.9968e-13),
}  # fmt: skip


def rows(d6, d8, d10, d16, d19, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (78.63, 1.2, (1.60311, 60.6)),  # 1
        (14.211, 7.85, None),
        (67.441, 1.8, (1.52996, 55.8)),
        (20.164, 1.47, None),
        (31.961, 3.56, (1.607, 27)),  # 5
        (554.791, d6, None),
        (39.378, 2.17, (1.48749, 70.2)),
        (-68.407, d8, None),
        (-27.462, 0.6, (1.65844, 50.9)),
        (192.247, d10, None),  # 10
        (39.474, 3.05, (1.54115, 48.3)),
        (-34.003, 0.52, None),
        (32.852, 3.4, (1.48749, 70.2)),
        (-27.367, 0.6, (1.84666, 23.8)),
        (-71.484, 1.0, None),  # 15
        (INF, d16, None),  # 16: stop
        (-144.634, 0.6, (1.6398, 34.5)),
        (13.08, 2.42, (1.73249, 29.3)),
        (38.276, d19, None),
        (237.247, 1.7, (1.52996, 55.8)),  # 20
        (165.297, 0.3, None),
        (230.092, 1.96, (1.51633, 64.1)),
        (-41.805, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9874733B2/embodiment-4")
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
