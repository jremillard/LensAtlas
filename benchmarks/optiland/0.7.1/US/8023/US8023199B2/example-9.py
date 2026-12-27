"""US8023199B2/example-9: zoom lens, 8 elements, 4.53 to 21.74 mm, f/3.5 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14
    1: (4.53, 3.5, 45.54, 17.86, 1.59, 2.51),
    2: (9.8, 5.09, None, 6.3, 6.48, 3.28),
    3: (21.74, 6.0, None, 1.5, 20.27, 2.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 5.48695e-04, -8.28778e-06, 3.64347e-08, 0.0),
    2: (-3.135, 1.05147e-03, 2.82178e-06, -3.13378e-07, 2.41864e-09),
    3: (0.0, -3.66588e-04, 0.0, 0.0, 0.0),
    4: (0.0, -1.53752e-04, -1.82943e-06, -4.03432e-08, 0.0),
    6: (-0.268, -3.67676e-04, 3.58032e-05, -5.87865e-06, 7.546e-07),
    7: (0.0, 5.45277e-04, 1.54624e-05, -2.83367e-06, 8.31427e-07),
    14: (0.0, 2.47487e-04, -4.26395e-06, 5.59056e-08, 0.0),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (-32.955, 0.7, (1.85135, 40.1)),  # 1
        (6.7, 1.68, None),
        (10.187, 2.0, (2.0017, 20.6)),
        (28.354, d4, None),
        (INF, 0.3, None),  # 5: stop
        (5.349, 2.0, (1.69839, 56.54)),
        (-20.502, 0.1, None),
        (10.179, 1.75, (1.83481, 42.71)),
        (-6.909, 0.6, (1.90366, 31.32)),
        (3.436, 0.6, None),  # 10
        (4.386, 1.1, (1.497, 81.54)),
        (5.639, d12, None),
        (604.034, 1.6, (1.85135, 40.1)),
        (-15.867, d14, None),
        (32.429, 1.2, (1.51633, 64.14)),  # 15
        (-27.967, 0.05, None),
        (INF, 0.4, (1.51633, 64.14)),
        (INF, 0.4, None),
        (INF, 0.4, (1.517, 64.2)),
        (INF, 0.36, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8023199B2/example-9")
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
