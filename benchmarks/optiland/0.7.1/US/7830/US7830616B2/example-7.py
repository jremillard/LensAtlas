"""US7830616B2/example-7: zoom lens, 6 elements, 7.01 to 19.76 mm, f/3.2 to 6.1. Optiland 0.7.1.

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
    1: (7.01, 3.2, 31.5, 8.29, 4.6, 2.17),
    2: (11.81, 4.3, None, 3.68, 9.03, 1.69),
    3: (19.76, 6.1, None, 0.87, 15.61, 1.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-1.14, 3.6165e-04, -1.3854e-06, 0.0),
    7: (3.56, 6.576e-04, 1.063e-05, -2.6831e-06),
    11: (0.0, -9.5386e-04, 1.7544e-04, -4.6617e-06),
    12: (2.16, 2.348e-04, 1.4068e-04, -2.3633e-06),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-55.4526, 0.8, (1.8348, 42.7)),  # 1
        (8.8195, 1.6, None),
        (8.6331, 1.1, (1.946, 18)),
        (11.5035, d4, None),
        (INF, 0.0, None),  # 5: stop
        (4.3365, 1.3, (1.592, 67.1)),
        (-15.2704, 0.1, None),
        (5.9716, 1.4, (1.755, 52.3)),
        (-19.3366, 0.5, (1.801, 35)),
        (2.8474, d10, None),  # 10
        (-306.9483, 1.7, (1.5327, 56.2)),
        (-8.636, d12, None),
        (INF, 0.3, (1.5444, 70.5)),
        (INF, 0.4, None),
        (INF, 0.5, (1.5163, 64.1)),  # 15
        (INF, 0.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7830616B2/example-7")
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
