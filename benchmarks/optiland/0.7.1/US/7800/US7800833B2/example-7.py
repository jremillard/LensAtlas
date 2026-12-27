"""US7800833B2/example-7: zoom lens, 9 elements, 5.12 to 49.08 mm, f/3.26 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d15, d17
    1: (5.12, 3.26, 40.23, 0.18, 16.03, 2.98, 4.0),
    2: (15.83, 4.97, None, 8.28, 8.34, 11.72, 3.73),
    3: (49.08, 6.0, None, 16.32, 1.61, 16.76, 3.27),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.23054e-05, 2.60212e-09, -3.07823e-10, 1.71458e-12),
    4: (7.869, 3.85724e-05, -1.69314e-06, 4.09224e-08, -3.42105e-10),
    5: (0.227, 4.89518e-05, 5.35203e-06, -5.51299e-07, 1.60553e-08),
    9: (-1.493, -3.26017e-04, 9.90185e-07, -1.35284e-07, -1.79042e-09),
    11: (0.781, -1.18366e-03, -2.67284e-05, -2.83249e-06, 2.20918e-08),
    12: (-2.672, 4.44282e-04, 1.65015e-05, -3.53535e-06, 3.82848e-07),
    16: (0.0, 5.39933e-05, -2.94851e-06, 0.0, 0.0),
    17: (0.0, 1.52333e-04, -7.37192e-06, 8.02981e-08, 0.0),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (19.302, 0.8, (2.0017, 20.64)),  # 1
        (15.365, 3.62, (1.58913, 61.14)),
        (-104.689, d3, None),
        (-93.884, 0.8, (1.83481, 42.71)),
        (6.716, 2.58, None),  # 5
        (-700.605, 1.68, (2.10225, 16.79)),
        (-19.733, 0.1, None),
        (-17.664, 0.8, (1.83481, 42.71)),
        (95.016, d9, None),
        (INF, 0.3, None),  # 10: stop
        (5.42, 2.49, (1.6935, 53.21)),
        (-19.583, 0.08, None),
        (5.498, 1.46, (1.497, 81.54)),
        (34.975, 0.54, (2.0033, 28.27)),
        (3.525, d15, None),  # 15
        (39.743, 3.0, (1.7433, 49.33)),
        (-13.961, d17, None),
        (INF, 0.4, (1.54771, 62.84)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),  # 20
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7800833B2/example-7")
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
