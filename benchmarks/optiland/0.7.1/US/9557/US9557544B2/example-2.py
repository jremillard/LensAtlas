"""US9557544B2/example-2: zoom lens, 5 elements, 2.89 to 8.86 mm, f/1.65 to 2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d5, d11
    1: (2.89, 1.65, 36.1, 6.73, 5.92, 4.11),
    2: (5.1, 2.07, 18.3, 2.45, 3.73, 6.3),
    3: (8.86, 2.8, 10.2, 2.59, 0.0, 10.03),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-0.214873, -9.10884e-04, 3.26896e-05, -6.86925e-06, 1.41488e-07),
    7: (0.0, 5.26521e-04, 1.07717e-04, -2.31364e-05, 1.15326e-06),
}  # fmt: skip


def rows(d4, d5, d11):
    """Surfaces 1 to 13: radius, thickness, (index, Abbe number)."""
    return [
        (-11.979, 0.5, (1.83481, 42.7)),  # 1
        (5.971, 0.52, None),
        (6.392, 1.11, (2.10205, 16.8)),
        (9.351, d4, None),
        (INF, d5, None),  # 5: stop
        (4.279, 2.38, (1.58313, 59.4)),
        (-48.85, 0.25, None),
        (13.046, 0.5, (1.84666, 23.9)),
        (4.0, 0.48, None),
        (5.967, 1.96, (1.713, 53.9)),  # 10
        (-15.011, d11, None),
        (INF, 1.6, (1.51, 60)),
        (INF, 1.22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9557544B2/example-2")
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
    # From surface 11, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[10:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
