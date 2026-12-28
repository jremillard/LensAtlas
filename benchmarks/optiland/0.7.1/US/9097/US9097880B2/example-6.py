"""US9097880B2/example-6: zoom lens, 9 elements, 18.2 to 52.1 mm, f/3.61 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d7, d14, d16, d18, d22
    1: (18.2, 3.61, 36.77, 19.67, 1.31, 9.31, 2.78, 7.36, 0.513227),
    2: (35.33, 5.31, 21.05, 5.92, 0.64, 6.78, 3.81, 19.22, 0.522898),
    3: (52.1, 7.0, 14.63, 1.77, -0.03, 6.09, 4.05, 30.02, 0.543629),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 2.00154e-05, -1.02309e-08, 5.62424e-10, -1.20907e-12),
    8: (0.0, 4.40958e-05, 8.31775e-08, 1.9521e-08, 0.0),
    14: (0.0, 3.80991e-04, 1.5393e-06, 2.47609e-07, 0.0),
}  # fmt: skip


def rows(d6, d7, d14, d16, d18, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (285.744, 0.7, (1.834, 37.2)),  # 1
        (18.42, 4.2, None),
        (-102.878, 0.7, (1.76802, 49.2)),
        (111.133, 0.12, None),
        (20.593, 2.2, (1.92286, 20.9)),  # 5
        (38.116, d6, None),
        (INF, d7, None),  # 7: stop
        (9.854, 3.1, (1.6935, 53.2)),
        (40.931, 0.46, None),
        (16.372, 3.0, (1.55332, 71.7)),  # 10
        (-18.056, 0.7, (1.78472, 25.7)),
        (49.252, 0.58, None),
        (-45.968, 0.9, (1.76802, 49.2)),
        (145.258, d14, None),
        (-542.068, 1.5, (1.84666, 23.8)),  # 15
        (-37.397, d16, None),
        (-12.055, 0.9, (1.804, 46.6)),
        (-25.1, d18, None),
        (INF, 1.2, (1.51633, 64.1)),
        (INF, 0.5, None),  # 20
        (INF, 0.5, (1.51633, 64.1)),
        (INF, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9097880B2/example-6")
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
