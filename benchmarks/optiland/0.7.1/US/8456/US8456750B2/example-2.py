"""US8456750B2/example-2: zoom lens, 6 elements, 4.066 to 19.162 mm, f/2.82 to 7.04. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10
    1: (4.066, 2.82, 40.02, 11.869, 4.132),
    2: (8.826, 4.15, 20.51, 4.093, 9.136),
    3: (19.162, 7.04, 9.63, 0.51, 20.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.326, -1.48e-04, -2.6613e-05, 4.8951e-06, -2.1788e-07),
    4: (0.0, -1.0459e-03, -2.3503e-05, 3.277e-06, -2.6985e-07),
    6: (-0.631, -3.7263e-04, 1.5056e-05, -2.0033e-06, 0.0),
    12: (0.0, 8.08393e-04, -4.095e-05, 1.295e-06, 0.0),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (-253.035, 0.7, (1.741, 52.7)),  # 1
        (4.5615, 1.15, None),
        (7.9749, 1.6, (1.6328, 23.4)),
        (23.3034, d4, None),
        (INF, 0.0, None),  # 5: stop
        (5.2777, 1.6, (1.76802, 49.2)),
        (-7.4133, 0.4, (1.84666, 23.8)),
        (-23.8156, 0.1, None),
        (4.581, 1.0, (1.6328, 23.4)),
        (2.7041, d10, None),  # 10
        (173.8613, 1.55, (1.5311, 56)),
        (-8.7671, 1.951, None),
        (INF, 0.71, (1.5168, 64.1)),
        (INF, 0.9, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8456750B2/example-2")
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
    # From surface 12, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[11:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
