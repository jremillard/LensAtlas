"""US9557544B2/example-4: zoom lens, 7 elements, 2.16 to 7.43 mm, f/1.45 to 2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d14
    1: (2.16, 1.45, 48.3, 13.64, 3.0),
    2: (4.11, 1.92, 22.5, 5.83, 5.25),
    3: (7.43, 2.75, 12.2, 1.96, 9.08),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-0.00729555, -8.44011e-05, -2.69894e-05, 5.18401e-06, -1.56963e-07, 6.04399e-09),
    9: (0.0, 1.4707e-03, -4.22941e-05, 1.10377e-05, -2.49627e-07, 0.0),
}  # fmt: skip


def rows(d6, d14):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (1356.085, 0.4, (1.883, 40.8)),  # 1
        (11.444, 1.11, None),
        (-20.156, 0.4, (1.83481, 42.7)),
        (6.335, 1.29, None),
        (10.194, 0.95, (2.10205, 16.8)),  # 5
        (23.887, d6, None),
        (INF, -0.7, None),  # 7: stop
        (5.282, 2.3, (1.6935, 53.2)),
        (503.803, 0.15, None),
        (4.971, 1.16, (1.48749, 70.2)),  # 10
        (9.228, 0.4, (1.92286, 18.9)),
        (3.792, 1.12, None),
        (9.038, 1.24, (1.6968, 55.5)),
        (-11.606, d14, None),
        (INF, 0.8, (1.51, 60)),  # 15
        (INF, 1.45, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9557544B2/example-4")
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
    # From surface 14, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[13:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
