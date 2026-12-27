"""US7859765B2/example-14: zoom lens, 8 elements, 6.46 to 18.61 mm, f/3.44 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d6, d9, d14, d16
    1: (6.46, 3.44, 33.53, 0.4, 14.01, 4.88, 7.9),
    2: (10.9, 4.45, None, 3.37, 6.19, 7.99, 9.64),
    3: (18.61, 6.0, None, 0.5, 1.8, 16.06, 8.84),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.52267e-04, -2.41321e-05, -5.09857e-07, 0.0),
    6: (25.185, 7.80396e-05, -4.41609e-06, -1.67386e-06, 1.09764e-07),
    9: (0.0, -2.27094e-05, 4.97956e-06, -5.1397e-07, 2.18806e-08),
    11: (0.0, -7.4844e-05, 7.22007e-06, -8.53979e-08, 0.0),
    14: (0.0, 1.2955e-03, 3.33359e-05, 5e-06, 0.0),
    15: (0.0, -1.82701e-04, 6.99789e-05, -9.58644e-06, 4.94067e-07),
}  # fmt: skip


def rows(d6, d9, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 0.7, (1.883, 40.76)),  # 1
        (9.344, 1.18, None),
        (INF, 6.5, (1.883, 40.76)),
        (INF, 0.2, None),
        (50.714, 1.5, (1.8061, 40.92)),  # 5
        (-21.604, d6, None),
        (-15.086, 0.8, (1.883, 40.76)),
        (11.246, 1.54, (1.82114, 24.06)),
        (-107.602, d9, None),
        (INF, -0.5, None),  # 10: stop
        (5.589, 2.3, (1.58313, 59.38)),
        (8.235, 0.6, (1.84666, 23.78)),
        (4.936, 2.5, (1.59201, 67.02)),
        (-321.369, d14, None),
        (-15.87, 1.0, (1.52542, 55.78)),  # 15
        (-22.081, d16, None),
        (INF, 0.5, (1.53996, 59.45)),
        (INF, 0.3, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.36, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7859765B2/example-14")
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
