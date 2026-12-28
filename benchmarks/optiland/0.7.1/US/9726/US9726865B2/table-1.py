"""US9726865B2/table-1: zoom lens, 16 elements, 28.86 to 105 mm, f/3.6 to 5.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d20, d23, d28
    1: (28.86, 3.6, 38.1, 3.114, 16.013, 1.743, 9.206, 47.336699),
    2: (55.03, 4.5, 21.0, 19.092, 7.623, 6.033, 4.916, 59.708429),
    3: (105.0, 5.4, 11.4, 34.569, 1.507, 8.618, 2.331, 73.964948),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.615e-05, -1.303e-08, -1.688e-11, 3.724e-13),
    24: (0.0, -1.841e-05, -5.053e-09, 1.403e-10, -9.226e-14),
    25: (0.0, 9.006e-06, -4.436e-09, -7.175e-11, 7.279e-13),
}  # fmt: skip


def rows(d5, d14, d20, d23, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (410.171, 1.96, (1.84666, 23.8)),  # 1
        (83.215, 5.64, (1.816, 46.6)),
        (-1277.157, 0.1, None),
        (50.036, 4.65, (1.7725, 49.6)),
        (105.613, d5, None),  # 5
        (143.187, 0.2, (1.52972, 42.7)),
        (95.477, 1.1, (1.883, 40.8)),
        (14.866, 5.36, None),
        (-46.875, 0.82, (1.816, 46.6)),
        (45.209, 0.6, None),  # 10
        (30.677, 4.71, (1.76182, 26.5)),
        (-31.071, 0.96, None),
        (-20.644, 1.03, (1.816, 46.6)),
        (-45.551, d14, None),
        (INF, 0.9, None),  # 15: stop
        (29.977, 3.95, (1.72916, 54.7)),
        (-291.473, 0.1, None),
        (33.388, 1.05, (1.68893, 31.1)),
        (12.573, 5.49, (1.497, 81.6)),
        (-156.076, d20, None),  # 20
        (-38.549, 0.8, (1.72916, 54.7)),
        (25.901, 2.0, (1.84666, 23.8)),
        (158.139, d23, None),
        (50.113, 5.61, (1.58913, 60.9)),
        (-23.973, 0.8, None),  # 25
        (-120.116, 1.0, (1.8061, 33.3)),
        (18.582, 5.74, (1.72916, 54.7)),
        (155.537, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9726865B2/table-1")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
