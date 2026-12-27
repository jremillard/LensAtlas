"""US7764444B2/example-3: zoom lens, 5 elements, 5.77 to 22.2 mm, f/2.91 to 6. Optiland 0.7.1.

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
    1: (5.77, 2.91, 38.25, 18.52, 1.8, 6.32),
    2: (11.0, 3.81, None, 7.05, 1.77, 10.62),
    3: (22.2, 6.0, None, 1.5, 19.36, 3.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.948, -1.22782e-04, 2.59208e-06, -2.23252e-07, 3.49305e-09),
    6: (-0.37, 9.73136e-05, 1.94831e-05, -1.31372e-06, 6.11195e-08),
    9: (0.0, 1.76178e-03, 1.06045e-04, -1.67422e-06, 1.30027e-06),
    12: (0.0, 2.35677e-04, -6.93308e-05, 5.91438e-06, -1.72314e-07),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-25.824, 0.7, (1.83441, 37.28)),  # 1
        (5.491, 1.41, None),
        (11.526, 2.0, (2.00069, 25.46)),
        (1050.736, d4, None),
        (INF, -0.51, None),  # 5: stop
        (4.676, 4.65, (1.53113, 55.3)),
        (-11.538, 0.1, None),
        (-29.249, 0.7, (1.92286, 20.88)),
        (17.47, 0.46, None),
        (INF, d10, None),  # 10
        (-69.689, 1.51, (1.53113, 55.3)),
        (-34.749, d12, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),  # 15
        (INF, 0.45, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7764444B2/example-3")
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
