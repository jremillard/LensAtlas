"""US8081253B2/example-8: zoom lens, 7 elements, 5.08 to 20.32 mm, f/2.62 to 6.11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d9, d11, d15
    1: (5.08, 2.62, 39.175, 13.39, 1.5, 2.0, 3.44),
    2: (8.03, 3.32, None, 7.44, 3.3, 4.08, 2.84),
    3: (20.32, 6.11, None, 0.8, 5.0, 15.54, 2.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 1.6394e-04, -1.77404e-06, 1.1085e-08),
    2: (-1.104, 4.7131e-04, 4.05687e-06, 0.0),
    6: (-1.64, 1.5766e-03, -8.51162e-06, 0.0),
    7: (0.0, 2.75909e-04, -1.55051e-05, 1.07061e-06),
    9: (0.401, 4.74056e-04, 7.93782e-05, 0.0),
    11: (0.0, 3.16241e-04, 2.13256e-05, 0.0),
    15: (-1.481, 3.76868e-04, -1.35515e-05, 1.26799e-07),
}  # fmt: skip


def rows(d4, d9, d11, d15):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (-170.588, 0.8, (1.8061, 40.92)),  # 1
        (5.417, 2.5, None),
        (11.124, 1.17, (1.94595, 17.98)),
        (26.213, d4, None),
        (INF, 0.3, None),  # 5: stop
        (4.583, 1.86, (1.59201, 67.02)),
        (-23.511, 0.1, None),
        (7.514, 1.42, (2.10225, 16.8)),
        (4.164, d9, None),
        (36.252, 1.0, (1.68893, 31.07)),  # 10
        (33.205, d11, None),
        (-20.0, 0.8, (1.52542, 55.78)),
        (-23.25, 0.1, None),
        (-100.0, 1.68, (1.52542, 55.78)),
        (-9.013, d15, None),  # 15
        (INF, 0.5, (1.54771, 62.84)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8081253B2/example-8")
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
