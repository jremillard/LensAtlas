"""US8878982B2/example-2: zoom lens, 14 elements, 3.2 to 31.25 mm, f/1.44 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d23, d26
    1: (3.2, 1.44, 26.59, 0.72, 7.76, 7.29, 3.97, 0.59),
    2: (12.02, 2.7, 7.41, 9.3, 1.12, 5.36, 2.23, 2.33),
    3: (31.25, 3.0, 2.85, 12.31, 1.97, 1.5, 3.96, 0.6),
}

ASPHERES = {  # surface: K, A5, A6, A7
    15: (-1.353, 7.355e-05, 0.0, -1.892e-06),
    16: (-28.77, 1.446e-04, 0.0, -2.575e-06),
}  # fmt: skip


def rows(d5, d13, d14, d23, d26):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (27.532, 0.85, (1.84666, 23.9)),  # 1
        (15.2, 3.55, (1.60311, 60.6)),
        (-7448.444, 0.2, None),
        (13.889, 2.17, (1.6968, 55.5)),
        (38.986, d5, None),  # 5
        (35.583, 0.65, (1.883, 40.8)),
        (6.294, 0.77, None),
        (16.05, 0.65, (1.83481, 42.7)),
        (4.25, 1.83, None),
        (-9.571, 0.6, (1.70154, 41.2)),  # 10
        (30.036, 0.17, None),
        (11.544, 1.47, (1.92286, 18.9)),
        (-41.8, d13, None),
        (INF, d14, None),  # 14: stop
        (9.394, 2.48, (1.72903, 54)),  # 15
        (-17.893, 0.17, None),
        (25.77, 0.6, (1.84666, 23.9)),
        (8.13, 0.52, None),
        (14.805, 3.15, (1.48749, 70.2)),
        (-7.265, 0.8, None),  # 20
        (-33.289, 1.6, (1.80518, 25.4)),
        (-6.812, 0.6, (1.70154, 41.2)),
        (7.222, d23, None),
        (8.04, 3.12, (1.713, 53.9)),
        (-6.371, 0.6, (1.94595, 18)),  # 25
        (-13.152, d26, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 3.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8878982B2/example-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
