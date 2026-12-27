"""US7800833B2/example-3: zoom lens, 9 elements, 5.14 to 49.07 mm, f/3.22 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d14, d16
    1: (5.14, 3.22, 40.2, 0.18, 16.03, 2.97, 3.93),
    2: (15.85, 4.92, None, 8.37, 8.55, 11.62, 3.71),
    3: (49.07, 6.0, None, 16.2, 1.75, 16.62, 3.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.14689e-05, 4.83606e-09, -2.02752e-10, 7.85884e-13),
    4: (9.178, 8.86386e-05, -2.97753e-06, 4.62415e-08, -3.04205e-10),
    5: (0.265, 1.50448e-04, 6.43712e-06, -2.33528e-07, -2.6616e-09),
    8: (-1.493, -3.07535e-04, -4.47187e-06, 2.37774e-07, -5.43727e-09),
    10: (0.822, -1.07173e-03, -3.12892e-05, -1.48549e-06, -1.40758e-08),
    11: (-3.282, 4.48842e-04, 3.09551e-06, -8.51889e-07, 1.92356e-07),
    15: (0.0, 3.25911e-05, 1.49778e-07, 0.0, 0.0),
    16: (0.0, 1.36486e-04, -4.26236e-06, 7.39509e-08, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (20.909, 0.8, (2.0017, 20.64)),  # 1
        (16.72, 3.62, (1.61881, 63.85)),
        (-99.283, d3, None),
        (-76.528, 0.8, (1.83481, 42.71)),
        (7.133, 2.58, None),  # 5
        (-206.923, 1.63, (2.10225, 16.79)),
        (-18.64, 0.8, (1.83481, 42.71)),
        (54.142, d8, None),
        (INF, 0.3, None),  # 9: stop
        (5.593, 2.49, (1.6935, 53.21)),  # 10
        (-19.473, 0.08, None),
        (5.572, 1.46, (1.497, 81.54)),
        (37.089, 0.71, (2.0033, 28.27)),
        (3.573, d14, None),
        (32.825, 3.0, (1.7433, 49.33)),  # 15
        (-14.479, d16, None),
        (INF, 0.4, (1.54771, 62.84)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7800833B2/example-3")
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
