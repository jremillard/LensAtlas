"""US8792181B2/example-2: zoom lens, 12 elements, 4.64 to 135 mm, f/3.61 to 10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d20, d23
    1: (4.64, 3.61, 35.72, 0.73, 17.71, 1.15, 1.64, 7.37),
    2: (26.13, 5.73, 8.43, 16.38, 4.35, 5.39, 4.04, 14.87),
    3: (135.0, 10.0, 1.64, 26.06, 0.45, 9.57, 23.55, 0.94),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.721454, -3.04318e-04, 3.12925e-05, -9.52299e-07, 5.44742e-07),
    13: (0.0, 4.92584e-04, 6.28861e-05, -4.23438e-06, 8.80236e-07),
    17: (0.0, 1.64464e-03, 1.664e-04, -1.34793e-05, 2.40701e-06),
    18: (-9.60867, -1.37845e-04, 1.43501e-04, -5.45282e-06, 1.61494e-06),
}  # fmt: skip


def rows(d5, d11, d18, d20, d23):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (41.396, 0.8, (1.84666, 23.9)),  # 1
        (24.872, 3.0, (1.497, 81.5)),
        (529.769, 0.1, None),
        (28.044, 2.2, (1.713, 53.9)),
        (137.149, d5, None),  # 5
        (2506.984, 0.42, (1.883, 40.8)),
        (5.554, 2.9, None),
        (-19.557, 0.4, (1.804, 46.6)),
        (29.885, 0.1, None),
        (11.622, 1.29, (1.95906, 17.5)),  # 10
        (46.749, d11, None),
        (8.696, 1.3, (1.62263, 58.2)),
        (-21.805, 1.65, None),
        (INF, 0.75, None),  # 14: stop
        (17.409, 0.5, (2.00069, 25.5)),  # 15
        (8.296, 0.33, None),
        (-92.16, 1.4, (1.55332, 71.7)),
        (-9.683, d18, None),
        (-124.437, 0.4, (1.883, 40.8)),
        (24.151, d20, None),  # 20
        (15.69, 2.8, (1.7725, 49.6)),
        (-28.965, 0.5, (1.95906, 17.5)),
        (-89.958, d23, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 1.33, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8792181B2/example-2")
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
