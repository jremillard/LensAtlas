"""US8325427B2/table-5: zoom lens, 7 elements, 3.5 to 10.5 mm, f/1.9 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d7, d16
    1: (3.5, 1.9, 57.2, 11.528, 8.398, 3.916221),
    2: (6.1, 2.3, 31.9, 2.894, 5.65, 6.664319),
    3: (10.5, 3.5, 18.5, 1.124, 0.999, 11.31518),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-0.394, -1.28e-04, -6.416e-06, -1.151e-06, 8.412e-08, -4.247e-10),
    9: (1.094, -5.724e-05, -1.788e-05, 7.279e-07, -4.153e-08, 2.25e-09),
    13: (0.164, -4.773e-04, -2.736e-05, -7.76e-07, -2.677e-08, -8.824e-10),
    14: (19.785, 2.837e-04, -2.564e-05, 4.84e-06, -6.551e-07, 2.301e-08),
}  # fmt: skip


def rows(d6, d7, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (25.785, 0.8, (1.816, 46.6)),  # 1
        (6.888, 4.325, None),
        (-60.025, 0.8, (1.757, 47.7)),
        (11.183, 0.469, None),
        (10.702, 2.376, (1.84666, 23.8)),  # 5
        (49.256, d6, None),
        (INF, d7, None),  # 7: stop
        (13.527, 1.619, (1.65, 60.7)),
        (-35.528, 0.1, None),
        (6.638, 2.434, (1.51742, 52.2)),  # 10
        (-56.869, 3.533, (1.80518, 25.5)),
        (5.386, 1.424, None),
        (8.198, 2.517, (1.61545, 59.5)),
        (-21.145, 1.26, None),
        (INF, 1.0, (1.5168, 64.2)),  # 15
        (INF, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8325427B2/table-5")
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
