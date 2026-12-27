"""US7859765B2/example-13: zoom lens, 9 elements, 6.25 to 14.4 mm, f/3.93 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d6, d9, d15, d18
    1: (6.25, 3.93, 34.795, 0.4, 13.07, 3.13, 7.95),
    2: (11.1, 5.22, None, 3.28, 4.35, 2.5, 14.4),
    3: (14.4, 6.0, None, 2.66, 1.83, 3.72, 16.34),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.043, 1.17983e-04, 6.5592e-06, -4.98744e-07, 1.30306e-08),
    5: (0.0, -1.66741e-04, -1.72272e-06, -1.85162e-06, 0.0),
    6: (17.698, -1.04265e-04, 9.53257e-06, -2.47236e-06, 6.91668e-08),
    9: (0.0, 4.52346e-05, 4.42125e-07, 1.29363e-07, -1.0153e-08),
    11: (0.0, -8.78437e-05, 2.23735e-06, -4.95027e-08, 0.0),
    15: (0.0, 1.32099e-03, 2.73111e-05, 5e-06, 0.0),
    16: (0.0, 9.50164e-05, 4.5697e-06, 1.0911e-06, -6.15435e-08),
}  # fmt: skip


def rows(d6, d9, d15, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 0.7, (1.85135, 40.1)),  # 1
        (7.333, 1.52, None),
        (INF, 6.1, (1.883, 40.76)),
        (INF, 0.2, None),
        (39.616, 1.5, (1.80139, 45.45)),  # 5
        (-20.144, d6, None),
        (-20.151, 0.8, (1.883, 40.76)),
        (11.329, 1.54, (1.82114, 24.06)),
        (-275.016, d9, None),
        (INF, -0.5, None),  # 10: stop
        (5.454, 2.3, (1.58313, 59.38)),
        (6.541, 0.3, None),
        (6.669, 0.6, (1.84666, 23.78)),
        (4.423, 2.5, (1.59201, 67.02)),
        (-125.446, d15, None),  # 15
        (-14.975, 1.0, (1.56732, 42.82)),
        (264.294, 1.5, (1.497, 81.54)),
        (-19.957, d18, None),
        (INF, 0.5, (1.53996, 59.45)),
        (INF, 0.3, None),  # 20
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7859765B2/example-13")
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
