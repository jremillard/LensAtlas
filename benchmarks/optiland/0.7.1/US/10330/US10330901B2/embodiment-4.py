"""US10330901B2/embodiment-4: zoom lens, 13 elements, 4.59 to 36.2 mm, f/1.65 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d16, d20, d25
    1: (4.59, 1.65, 69.4, 50.36, 2.92, 1.79, 8.13),
    2: (10.16, 2.73, 30.4, 31.48, 6.08, 22.49, 3.14),
    3: (36.2, 5.0, 8.46, 3.16, 28.77, 28.12, 3.14),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.825793, 9.12188e-06, -9.38055e-08, 1.88023e-09, -1.23658e-12),
    11: (0.0, 2.4146e-05, -1.0706e-07, 1.82908e-09, 0.0),
    17: (0.0, -5.13752e-05, 2.11295e-06, -3.19932e-08, 0.0),
    18: (9.82383, -1.42999e-04, 1.1685e-06, -5.19165e-08, 0.0),
}  # fmt: skip


def rows(d8, d16, d20, d25):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (43.384, 1.9, (1.91082, 35.3)),  # 1
        (21.286, 7.07, None),
        (52.09, 1.3, (1.59522, 67.7)),
        (15.001, 10.71, None),
        (-46.673, 1.0, (1.59522, 67.7)),  # 5
        (47.874, 0.12, None),
        (32.453, 2.11, (1.99692, 16.4)),
        (65.239, d8, None),
        (INF, 1.0, None),  # 9: stop
        (22.569, 3.82, (1.88202, 37.2)),  # 10
        (-87.741, 2.14, None),
        (29.118, 2.03, (1.497, 81.5)),
        (-105.176, 0.6, (1.84666, 23.9)),
        (16.837, 0.74, None),
        (27.46, 3.1, (1.497, 81.5)),  # 15
        (-22.933, d16, None),
        (-16.58, 0.5, (1.58313, 59.4)),
        (24.438, 5.3, None),
        (-26.969, 2.53, (1.7725, 49.6)),
        (-15.267, d20, None),  # 20
        (18.113, 4.34, (1.59522, 67.7)),
        (-567.696, 0.11, None),
        (52.031, 3.56, (1.59522, 67.7)),
        (-28.137, 0.7, (1.85478, 24.8)),
        (-173.795, d25, None),  # 25
        (INF, 1.75, (1.51633, 64.1)),
        (INF, 0.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10330901B2/embodiment-4")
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
