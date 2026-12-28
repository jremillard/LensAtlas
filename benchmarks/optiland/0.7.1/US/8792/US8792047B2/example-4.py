"""US8792047B2/example-4: zoom lens, 13 elements, 3.91 to 162.78 mm, f/2.87 to 7.07. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d20, d25
    1: (3.91, 2.87, 40.47, 0.8, 28.91, 13.91, 2.4, 9.35),
    2: (11.88, 4.93, 18.06, 15.61, 16.47, 0.5, 6.85, 15.29),
    3: (162.78, 7.07, 1.36, 63.97, 0.61, 0.31, 12.92, 11.83),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.194279, -2.44163e-06, 4.95673e-07, -2.2138e-08, 5.49114e-10),
    16: (600.981, 1.28301e-04, 7.08493e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d20, d25):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (123.517, 1.8, (1.834, 37.2)),  # 1
        (49.043, 6.0, (1.497, 81.5)),
        (-173.716, 0.2, None),
        (41.868, 3.5, (1.59282, 68.6)),
        (126.408, d5, None),  # 5
        (103.274, 1.0, (1.94, 36)),
        (8.518, 3.1, None),
        (32.657, 0.7, (1.83481, 42.7)),
        (15.173, 2.0, None),
        (-53.198, 0.7, (1.7725, 49.6)),  # 10
        (32.604, 0.2, None),
        (16.861, 1.8, (1.92286, 18.9)),
        (219.777, d13, None),
        (INF, d14, None),  # 14: stop
        (9.446, 3.3, (1.55332, 71.7)),  # 15
        (-148.505, 2.0, None),
        (23.123, 1.3, (1.83481, 42.7)),
        (6.102, 2.9, (1.497, 81.5)),
        (-61.864, 0.3, None),
        (INF, d20, None),  # 20
        (-54.404, 0.7, (1.48749, 70.2)),
        (26.024, 2.0, None),
        (28.146, 2.3, (1.83481, 42.7)),
        (-13.313, 0.6, (1.84666, 23.8)),
        (-59.884, d25, None),  # 25
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8792047B2/example-4")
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
