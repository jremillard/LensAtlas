"""US8023199B2/example-10: zoom lens, 7 elements, 4.53 to 21.74 mm, f/3.5 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14
    1: (4.53, 3.5, 46.035, 19.57, 3.4, 4.24),
    2: (9.8, 4.75, None, 7.3, 7.44, 5.33),
    3: (21.74, 6.0, None, 1.5, 21.56, 2.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 7.01525e-04, -1.05131e-05, 4.56206e-08, 0.0),
    2: (-3.135, 1.40211e-03, 4.07568e-06, 5.95034e-08, -8.0456e-09),
    3: (0.0, -4.11128e-05, 0.0, 0.0, 0.0),
    4: (0.0, 1.00636e-04, -6.3929e-06, -3.88316e-08, 0.0),
    6: (-0.503, -5.04468e-05, 3.99543e-05, -6.91907e-06, 7.546e-07),
    7: (0.0, 4.43178e-04, 3.59271e-05, -7.84938e-06, 1.06221e-06),
    11: (0.0, -1.75199e-05, -1.50346e-05, 2.47379e-06, 0.0),
    12: (0.0, -2.30795e-05, 4.2338e-06, 6.32128e-07, 0.0),
    13: (0.0, 4.16931e-05, -3.12374e-06, 1.56048e-07, 0.0),
    14: (0.0, 1.01805e-03, -2.11784e-05, 1.32318e-06, 0.0),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (-30.134, 0.7, (1.85135, 40.1)),  # 1
        (6.7, 1.52, None),
        (10.0, 2.0, (2.0017, 20.6)),
        (19.715, d4, None),
        (INF, 0.3, None),  # 5: stop
        (5.585, 2.0, (1.691, 54.82)),
        (-23.851, 0.1, None),
        (102.158, 1.75, (1.83481, 42.71)),
        (26.425, 0.6, (1.90366, 31.32)),
        (4.922, 0.6, None),  # 10
        (6.856, 1.8, (1.497, 81.54)),
        (-16.833, d12, None),
        (20.501, 0.86, (1.497, 81.54)),
        (19.414, d14, None),
        (INF, 0.4, (1.51633, 64.14)),  # 15
        (INF, 0.4, None),
        (INF, 0.4, (1.517, 64.2)),
        (INF, 0.36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8023199B2/example-10")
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
    # From surface 14, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[13:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
