"""US7835089B2/example-4: zoom lens, 12 elements, 5.152 to 24.237 mm, f/4.11 to 6.11. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d11, d17, d20, d23, d27
    1: (5.15199, 4.10656, 40.12682, 0.5, 9.13656, 8.87526, 1.0, 6.11479, 0.599494),
    2: (10.14959, 4.47665, None, 5.31289, 4.32368, 5.78781, 2.33169, 7.87054, 0.599003),
    3: (24.23671, 6.1149, None, 9.03655, 0.6, 1.0, 2.92853, 12.06151, 0.596921),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -8.5868e-05, -3.059e-07, -2.0722e-09),
    6: (0.0, 8.0251e-06, 7.3125e-09, -2.2613e-09),
    8: (0.0, -4.1755e-04, -1.7098e-06, 2.2834e-08),
    14: (0.0, 8.4863e-05, 0.0, 0.0),
    18: (-0.105, -1.4033e-04, 2.286e-06, 0.0),
}  # fmt: skip


def rows(d6, d11, d17, d20, d23, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (24.4338, 0.7, (1.92286, 20.88)),  # 1
        (8.534, 2.7674, None),
        (INF, 8.4, (1.84666, 23.78)),
        (INF, 0.2, None),
        (13.9639, 2.55, (1.6935, 53.31)),  # 5
        (-17.0828, d6, None),
        (-32.5, 0.7, (1.76546, 46.73)),
        (6.4884, 0.9134, None),
        (-25.5105, 0.4, (1.882997, 40.76)),
        (6.817, 1.8, (1.92286, 20.88)),  # 10
        (-271.6795, d11, None),
        (INF, 0.3, None),  # 12: stop
        (9.884, 1.3, (1.60606, 57.45)),
        (-22.2846, 0.1, None),
        (7.1506, 1.55, (1.518229, 58.93)),  # 15
        (-15.3314, 0.4, (1.882997, 40.76)),
        (9.1229, d17, None),
        (14.454, 3.45, (1.6935, 53.22)),
        (-5.9015, 0.6, (1.903658, 31.31)),
        (-11.3005, d20, None),  # 20
        (13.5798, 2.6, (1.603001, 65.44)),
        (-7.4747, 0.4, (1.834, 37.16)),
        (11.3288, d23, None),
        (INF, 0.21, (1.51633, 64.14)),
        (INF, 1.0, None),  # 25
        (INF, 0.5, (1.51633, 64.14)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7835089B2/example-4")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
