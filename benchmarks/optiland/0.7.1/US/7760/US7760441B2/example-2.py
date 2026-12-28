"""US7760441B2/example-2: zoom lens, 8 elements, 6.45 to 31 mm, f/3.8 to 5.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d4, d9, d14, d16
    1: (6.45, 3.8, 32.15, 0.37, 9.99, 4.12, 4.3),
    2: (9.42, 4.69, 23.17, 1.07, 7.12, 8.23, 4.07),
    3: (13.86, 4.96, 15.59, 5.05, 4.81, 8.95, 4.96),
    4: (20.85, 5.33, 10.39, 9.1, 3.48, 11.07, 4.05),
    5: (31.0, 5.65, 7.11, 11.71, 1.09, 12.49, 4.06),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-123.822, 3.35608e-04, 6.2697e-07, 9.32877e-09, 2.68311e-11),
    6: (2.188, 1.74251e-04, -1.51404e-05, 4.03487e-08, -4.07113e-11),
    11: (-1.796, 1.7932e-03, 1.26608e-06, -2.43435e-09, -3.29548e-11),
    12: (2.351, 6.63127e-04, -3.95308e-06, 8.95305e-09, 1.76054e-11),
    15: (-5.973, 2.08145e-04, -3.1122e-07, -3.39168e-09, -4.12341e-11),
}  # fmt: skip


def rows(d4, d9, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (20.246, 0.7, (1.84666, 23.78)),  # 1
        (13.427, 0.3, None),
        (14.788, 3.31, (1.741, 52.64)),
        (-132.762, d4, None),
        (-29.056, 0.7, (1.52542, 55.78)),  # 5
        (8.31, 2.29, None),
        (-9.171, 0.55, (1.883, 40.76)),
        (47.831, 1.35, (1.92286, 18.9)),
        (-22.979, d9, None),
        (INF, 0.0, None),  # 10: stop
        (4.028, 2.4, (1.73077, 40.51)),
        (-25.22, 0.1, None),
        (6.662, 0.54, (1.92286, 18.9)),
        (2.948, d14, None),
        (28.7, 2.0, (1.6779, 55.34)),  # 15
        (-17.606, d16, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.59, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7760441B2/example-2")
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
