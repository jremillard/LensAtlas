"""US7764444B2/example-7: zoom lens, 5 elements, 5.77 to 22.2 mm, f/3.03 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (5.77, 3.03, 38.21, 20.32, 4.61, 3.2),
    2: (11.0, 4.04, None, 8.85, 4.93, 6.9),
    3: (22.2, 6.0, None, 1.76, 16.16, 3.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.874, -7.71601e-07, 1.06555e-06, -1.12551e-07, 1.12285e-09),
    6: (-0.337, 3.85561e-04, 3.03587e-05, 1.4161e-06, -1.74735e-08),
    9: (0.0, 2.45896e-03, 2.15918e-04, -1.09896e-05, 4.84776e-06),
    11: (0.0, 2.11122e-04, -2.63091e-05, 8.17161e-07, 0.0),
    12: (0.0, 5.70496e-04, -9.91714e-05, 7.13556e-06, -2.2503e-07),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-37.066, 0.5, (1.834, 37.16)),  # 1
        (5.581, 1.42, None),
        (10.74, 2.0, (2.00069, 25.46)),
        (70.141, d4, None),
        (INF, -0.51, None),  # 5: stop
        (4.028, 4.17, (1.53113, 55.3)),
        (-8.036, 0.1, None),
        (-9.359, 0.7, (2.00069, 25.46)),
        (54.813, 0.46, None),
        (INF, d10, None),  # 10
        (-313.258, 1.0, (1.53113, 55.3)),
        (61.705, d12, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),  # 15
        (INF, 0.45, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7764444B2/example-7")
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
    # From surface 12, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[11:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
