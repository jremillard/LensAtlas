"""US8446679B2/table-9: zoom lens, 8 elements, 18.6 to 52.99 mm, f/3.6 to 6.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d16, d18
    1: (18.6, 3.6, 43.0, 13.529, 7.464, 3.617, 0.999852),
    2: (28.0, 4.9, 28.5, 8.613, 4.095, 14.826, 1.000383),
    3: (52.99, 6.7, 15.2, 2.0, 1.0, 40.651, 1.00736),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -6.45e-05, 3.34e-07, 0.0),
    10: (0.0, 3.484e-05, 3.835e-07, 0.0),
    11: (0.0, 2.09e-05, 3.044e-07, 0.0),
    14: (0.0, -5.136e-05, -2.85e-07, -3.297e-10),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (436.154, 1.2, (1.618, 63.4)),  # 1
        (12.09, 3.223, None),
        (14.679, 2.275, (1.84666, 23.8)),
        (21.358, d4, None),
        (INF, 2.55, None),  # 5: stop
        (15.119, 5.946, (1.497, 81.6)),
        (-12.709, 3.801, (1.90366, 31.3)),
        (-42.498, 1.13, None),
        (58.643, 3.725, (1.59201, 67)),
        (-16.736, d10, None),  # 10
        (35.815, 1.5, (1.52538, 56.3)),
        (15.48, 3.177, None),
        (-37.301, 2.498, (1.60641, 27.2)),
        (-20.712, 2.579, None),
        (-10.047, 1.2, (1.60311, 60.7)),  # 15
        (-26.977, d16, None),
        (INF, 2.0, (1.51633, 64.1)),
        (INF, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8446679B2/table-9")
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
