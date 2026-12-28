"""US9715090B2/embodiment-6: zoom lens, 17 elements, 4.29 to 146.39 mm, f/1.65 to 5. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d7, d15, d22, d27
    1: (4.29, 1.65, 34.94, 0.6, 29.6, 5.88, 4.29),
    2: (59.58, 4.58, 2.88, 25.78, 4.42, 2.01, 8.16),
    3: (146.39, 5.0, 1.17, 29.21, 0.99, 9.67, 0.49),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, -3.39995e-05, 6.36518e-08, 9.11597e-10, -6.90885e-12),
    18: (0.0, 8.91588e-06, 2.52342e-07, 0.0, 0.0),
    23: (0.0, -1.25889e-04, 7.07707e-07, -1.12887e-08, 1.35577e-10),
}  # fmt: skip


def rows(d7, d15, d22, d27):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (52.53, 1.3, (2.00069, 25.5)),  # 1
        (33.828, 5.14, (1.43875, 94.9)),
        (508.759, 0.1, None),
        (39.119, 2.88, (1.497, 81.5)),
        (115.074, 0.1, None),  # 5
        (29.746, 3.15, (1.67776, 57.9)),
        (87.21, d7, None),
        (96.118, 0.45, (2.001, 29.1)),
        (6.362, 2.92, None),
        (-22.4, 1.2, (1.95906, 17.5)),  # 10
        (-11.647, 0.4, (2.001, 29.1)),
        (29.403, 0.1, None),
        (15.877, 2.3, (1.95906, 17.5)),
        (-21.598, 0.4, (2.001, 29.1)),
        (-11361.397, d15, None),  # 15
        (INF, 1.5, None),  # 16: stop
        (17.56, 2.22, (1.76802, 49.2)),
        (324.482, 0.1, None),
        (27.159, 1.92, (1.43875, 94.9)),
        (-190.306, 0.1, None),  # 20
        (72.053, 0.6, (1.94436, 23.6)),
        (31.893, d22, None),
        (30.396, 1.71, (1.55332, 71.7)),
        (-36.711, 0.1, None),
        (19.678, 0.5, (1.95906, 17.5)),  # 25
        (13.484, 2.92, (1.43875, 94.9)),
        (-21.276, d27, None),
        (-21.221, 0.5, (1.9996, 29.3)),
        (9.841, 1.37, None),
        (45.847, 1.33, (1.80816, 22.8)),  # 30
        (-12.172, 0.5, None),
        (INF, 2.2, (1.516, 64.2)),
        (INF, 3.89, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9715090B2/embodiment-6")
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
    # From surface 31, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[30:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
