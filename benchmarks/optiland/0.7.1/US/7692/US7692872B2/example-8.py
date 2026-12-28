"""US7692872B2/example-8: zoom lens, 10 elements, 5.14 to 48.77 mm, f/3.34 to 5.94. Optiland 0.7.1.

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
    1: (5.14, 3.34, 39.7, 0.2, 16.01, 3.81, 3.65),
    2: (8.83, 4.22, 23.475, 3.68, 11.71, 8.26, 3.35),
    3: (15.86, 5.04, 13.43, 8.61, 8.09, 12.21, 3.62),
    4: (28.04, 5.74, 7.775, 13.19, 5.18, 15.58, 3.49),
    5: (48.77, 5.94, 4.52, 16.98, 1.13, 16.47, 3.45),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 6.40596e-06, 2.90241e-09, -1.31621e-10, 5.56532e-13),
    4: (9.661, 6.64183e-05, -1.72799e-07, -3.0765e-08, 2.41368e-10),
    6: (0.487, 1.64831e-04, 1.00413e-05, 2.05487e-07, -1.14355e-08),
    9: (-2.956, -3.23248e-04, -5.07611e-06, 2.2998e-07, -1.0995e-08),
    11: (0.983, -1.14283e-03, -3.98324e-05, -1.29308e-06, -7.14395e-08),
    12: (-9.537, 3.2731e-04, -5.55283e-06, 2.95069e-07, 1.14587e-07),
    16: (0.0, 6.07309e-05, -1.51566e-06, 0.0, 0.0),
    17: (0.0, 8.53815e-05, -4.11223e-06, 4.70838e-08, 0.0),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (25.439, 0.8, (2.0017, 20.64)),  # 1
        (17.417, 3.62, (1.7725, 49.6)),
        (-175.427, d3, None),
        (-298.762, 0.6, (1.83215, 52.64)),
        (5.81, 0.18, (1.63494, 23.22)),  # 5
        (6.908, 2.77, None),
        (-52.263, 1.36, (2.10225, 16.79)),
        (-20.087, 0.7, (1.83481, 42.71)),
        (-439.754, d9, None),
        (INF, 0.3, None),  # 10: stop
        (5.672, 2.38, (1.6935, 53.21)),
        (-19.883, 0.1, None),
        (5.524, 1.46, (1.497, 81.54)),
        (28.65, 0.7, (2.0033, 28.27)),
        (3.573, d15, None),  # 15
        (22.853, 2.63, (1.76802, 49.24)),
        (-19.395, d17, None),
        (INF, 0.4, (1.54771, 62.84)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),  # 20
        (INF, 0.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7692872B2/example-8")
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
