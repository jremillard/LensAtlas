"""US8243183B2/example-9: zoom lens, 12 elements, 5.07 to 23.87 mm, f/3.57 to 5.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d11, d12, d22, d24
    1: (5.07, 3.57, 39.915, 1.25, 9.04, 7.9, 2.79, 2.43),
    2: (11.7, 4.63, None, 7.44, 2.84, 5.36, 5.66, 2.1),
    3: (23.87, 5.3, None, 9.66, 0.63, 0.33, 10.59, 2.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (1.433, -7.13124e-05, 1.89271e-07, 3.31269e-08, -1.10821e-09),
    6: (-0.157, 2.66448e-05, -7.73483e-08, 4.36295e-08, -1.13984e-09),
    7: (-1.031, -1.68166e-04, 2.08512e-05, -9.33647e-07, -5.68618e-09),
    8: (-1.0, -2.54673e-04, 1.98194e-05, -3.58936e-07, -4.39942e-08),
    13: (-0.404, -1.67728e-04, 7.0598e-06, -2.4427e-07, 1.15735e-08),
    14: (22.944, 4.5336e-04, 9.35103e-06, -3.89252e-07, 2.28561e-08),
}  # fmt: skip


def rows(d6, d11, d12, d22, d24):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (23.103, 0.6, (2.00069, 25.46)),  # 1
        (7.285, 3.14, None),
        (INF, 8.2, (1.84666, 23.78)),
        (INF, 0.2, None),
        (25.024, 2.79, (1.6779, 55.34)),  # 5
        (-10.92, d6, None),
        (-11.963, 0.48, (1.83481, 42.71)),
        (91.46, 0.27, None),
        (-56.289, 1.44, (1.92286, 20.88)),
        (-8.809, 0.49, (1.883, 40.76)),  # 10
        (96.949, d11, None),
        (INF, d12, None),  # 12: stop
        (6.308, 3.1, (1.51633, 64.14)),
        (-24.594, 0.1, None),
        (14.834, 2.8, (1.497, 81.54)),  # 15
        (-6.028, 0.5, (1.7859, 44.2)),
        (-11.885, 0.1, None),
        (12.456, 2.05, (1.76182, 26.52)),
        (-7.727, 0.48, (2.00069, 25.46)),
        (3.962, 0.6, None),  # 20
        (5.509, 1.14, (1.62004, 36.26)),
        (10.651, d22, None),
        (-16.253, 1.31, (1.51633, 64.14)),
        (-9.085, d24, None),
        (INF, 0.5, (1.51633, 64.14)),  # 25
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8243183B2/example-9")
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
