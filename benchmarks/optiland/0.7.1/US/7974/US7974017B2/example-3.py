"""US7974017B2/example-3: zoom lens, 7 elements, 4.53 to 21.74 mm, f/2.88 to 6. Optiland 0.7.1.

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
    1: (4.53, 2.88, 45.855, 19.37, 0.38, 1.6, 2.2),
    2: (11.5, 4.63, None, 5.47, 6.22, 3.0, 1.88),
    3: (21.74, 6.0, None, 1.5, 12.06, 6.6, 1.11),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 5.05758e-04, -1.12252e-05, 7.90775e-08, 0.0),
    2: (0.0, 2.15817e-04, -2.6306e-06, -4.76639e-07, 5.15438e-09),
    6: (0.0, -8.68109e-04, -2.65511e-05, -1.34727e-06, 0.0),
    7: (0.0, 1.56167e-04, -3.19277e-05, -4.07166e-07, 0.0),
    13: (0.0, 1.98305e-04, -1.3164e-05, 0.0, 0.0),
    14: (0.0, 7.71052e-04, 0.0, 0.0, 0.0),
    15: (0.0, 1.33872e-03, -4.76756e-06, 9.00844e-08, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (-30.301, 0.7, (1.85135, 40.1)),  # 1
        (7.369, 1.7, None),
        (12.063, 2.4, (1.92286, 20.88)),
        (52.975, d4, None),
        (INF, 0.0, None),  # 5: stop
        (6.148, 2.5, (1.497, 81.54)),
        (-10.92, 0.05, None),
        (7.355, 2.2, (1.883, 40.76)),
        (-8.823, 0.5, (1.90366, 31.32)),
        (3.9, 1.65, None),  # 10
        (INF, d11, None),
        (-30.701, 0.9, (1.497, 81.54)),
        (-422.356, d13, None),
        (29.42, 2.0, (1.85135, 40.1)),
        (-14.825, d15, None),  # 15
        (INF, 0.5, (1.53996, 59.45)),
        (INF, 0.5, None),
        (INF, 0.49, (1.51633, 64.14)),
        (INF, 0.36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7974017B2/example-3")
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
