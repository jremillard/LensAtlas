"""US7974017B2/example-4: zoom lens, 7 elements, 4.53 to 21.74 mm, f/2.88 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13, d15
    1: (4.53, 2.88, 45.7, 19.52, 0.43, 1.6, 2.0),
    2: (11.5, 4.6, None, 5.44, 5.84, 3.0, 1.93),
    3: (21.74, 6.0, None, 1.5, 12.53, 5.5, 1.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 5.68001e-04, -1.2003e-05, 8.15486e-08, 0.0),
    2: (0.0, 2.82841e-04, -2.88733e-07, -5.89488e-07, 5.87539e-09),
    6: (0.0, -8.90873e-04, -2.94121e-05, -1.92528e-06, 0.0),
    7: (0.0, 1.31105e-04, -3.51792e-05, -8.90851e-07, 0.0),
    13: (0.0, 1.98305e-04, -1.3164e-05, 0.0, 0.0),
    14: (0.0, 5e-04, 0.0, 0.0, 0.0),
    15: (0.0, 1.04752e-03, -1.19212e-05, 4.55281e-07, -7.25591e-09),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (-31.636, 0.7, (1.85135, 40.1)),  # 1
        (7.24, 1.7, None),
        (11.787, 2.4, (1.92286, 20.88)),
        (48.425, d4, None),
        (INF, 0.0, None),  # 5: stop
        (6.348, 2.5, (1.497, 81.54)),
        (-9.947, 0.05, None),
        (6.622, 2.2, (1.883, 40.76)),
        (-97.64, 0.5, (2.0033, 28.27)),
        (3.863, 1.65, None),  # 10
        (INF, d11, None),
        (-23.453, 0.9, (1.497, 81.54)),
        (-422.356, d13, None),
        (25.456, 2.0, (1.85135, 40.1)),
        (-14.86, d15, None),  # 15
        (INF, 0.5, (1.53996, 59.45)),
        (INF, 0.5, None),
        (INF, 0.49, (1.51633, 64.14)),
        (INF, 0.36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7974017B2/example-4")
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
    # From surface 15, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[14:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
