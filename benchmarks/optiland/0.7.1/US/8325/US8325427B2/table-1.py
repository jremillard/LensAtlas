"""US8325427B2/table-1: zoom lens, 7 elements, 3.5 to 10 mm, f/1.9 to 3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d7, d16
    1: (3.5, 1.9, 58.4, 13.647, 7.837, 3.802471),
    2: (5.9, 2.2, 33.1, 3.976, 5.315, 6.324213),
    3: (10.0, 3.2, 19.4, 0.994, 1.007, 10.63099),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (0.516, -1.547e-04, 6.99e-06, -1.918e-06, 6.945e-08, 5.57e-10),
    14: (29.412, 5.734e-04, -1.424e-05, 6.845e-06, -7.4e-07, 2.65e-08),
}  # fmt: skip


def rows(d6, d7, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (35.312, 1.0, (1.788, 47.5)),  # 1
        (7.675, 4.59, None),
        (-38.676, 0.9, (1.7725, 49.6)),
        (12.038, 0.607, None),
        (12.59, 2.652, (1.80518, 25.5)),  # 5
        (1010.743, d6, None),
        (INF, d7, None),  # 7: stop
        (17.929, 1.52, (1.7725, 49.6)),
        (-38.828, 0.1, None),
        (7.264, 3.105, (1.54814, 45.8)),  # 10
        (-17.611, 3.8, (1.84666, 23.8)),
        (6.274, 1.651, None),
        (8.897, 2.529, (1.7, 54.2)),
        (-26.122, 1.26, None),
        (INF, 1.0, (1.5168, 64.2)),  # 15
        (INF, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8325427B2/table-1")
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
    # From surface 14, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[13:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
