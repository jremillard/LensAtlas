"""US8421904B2/example-5: zoom lens, 7 elements, 5.35 to 25.24 mm, f/1.8 to 7.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d5, d12, d13
    1: (5.35, 1.8, 36.63, 19.07, 0.3, 1.02, 4.7),
    2: (15.3, 5.0, 16.83, 4.41, 0.05, 0.48, 17.24),
    3: (25.24, 7.07, 10.39, 1.5, -0.2, -0.05, 29.77),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-754512000.0, -2.00199e-04, 4.38478e-06, -4.09465e-08, 1.23737e-10),
    2: (-2.01838, 4.15123e-04, -5.93056e-06, 2.17447e-07, -2.68209e-09),
    6: (-0.337014, -3.29573e-05, -8.25253e-07, 0.0, 0.0),
    7: (21785000.0, 6.09128e-05, -4.64292e-07, 0.0, 0.0),
    12: (151.515, 1.78466e-05, 4.71363e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d5, d12, d13):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (19712.592, 0.9, (1.84954, 40.1)),  # 1
        (6.198, 3.12, None),
        (13.653, 1.75, (1.92286, 18.9)),
        (32.321, d4, None),
        (INF, d5, None),  # 5
        (7.421, 2.5, (1.7433, 49.3)),
        (21506.64, 0.2, None),
        (5.528, 2.2, (1.4586, 90.2)),
        (29.152, 0.5, (2.0033, 28.3)),
        (4.076, 1.36, None),  # 10
        (12.158, 1.7, (1.6935, 53.2)),
        (-40.155, d12, None),
        (INF, d13, None),  # 13: stop
        (18.733, 1.7, (1.6968, 55.5)),
        (1382.499, 2.4, None),  # 15
        (INF, 1.05, (1.51633, 64.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8421904B2/example-5")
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
