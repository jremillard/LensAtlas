"""US8421904B2/example-4: zoom lens, 7 elements, 5.36 to 25.24 mm, f/1.8 to 6.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d5, d12
    1: (5.36, 1.8, 36.6, 16.13, 4.0, 4.57),
    2: (15.3, 5.0, 16.83, 2.82, 1.9, 16.66),
    3: (25.24, 6.08, 10.39, 1.65, -0.2, 28.75),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-754512000.0, -1.57884e-04, 3.9999e-06, -4.60508e-08, 1.91636e-10),
    2: (-2.11313, 4.29499e-04, -3.53813e-06, 1.22486e-07, -1.73905e-09),
    6: (-0.29294, -5.0072e-05, -2.0923e-06, 0.0, 0.0),
    7: (8112820.0, 6.57682e-05, -9.86821e-07, 0.0, 0.0),
    12: (154.107, -6.97739e-05, -1.03987e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d5, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 0.9, (1.84954, 40.1)),  # 1
        (6.466, 3.05, None),
        (13.812, 1.75, (1.92286, 18.9)),
        (32.567, d4, None),
        (INF, d5, None),  # 5: stop
        (7.326, 2.5, (1.7433, 49.3)),
        (12926.791, 0.2, None),
        (5.59, 2.05, (1.4586, 90.2)),
        (23.95, 0.5, (2.0033, 28.3)),
        (4.043, 1.25, None),  # 10
        (12.841, 1.7, (1.6935, 53.2)),
        (-41.318, d12, None),
        (21.428, 1.7, (1.6968, 55.5)),
        (-291.759, 3.55, None),
        (INF, 1.05, (1.51633, 64.1)),  # 15
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8421904B2/example-4")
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
