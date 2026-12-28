"""US11073684B2/data-5: zoom lens, 12 elements, 18.54 to 58.79 mm, f/4.12 to 5.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d12, d14, d22
    1: (18.54, 4.12, 28.34, 0.9, 22.28, 4.71, 4.83, 35.91),
    2: (35.23, 4.93, 15.85, 15.2, 9.54, 5.81, 3.73, 46.09),
    3: (58.79, 5.82, 9.65, 27.02, 3.72, 7.56, 1.98, 55.56),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (-720.897, -1.51321e-05, 2.4279e-06, -4.96675e-08, 6.94423e-10, -3.88085e-12),
}  # fmt: skip


def rows(d3, d9, d12, d14, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (50.207, 1.5, (1.84666, 23.8)),  # 1
        (33.336, 7.58, (1.72, 50.2)),
        (268.925, d3, None),
        (42.581, 1.1, (1.90043, 37.4)),
        (11.665, 7.84, None),  # 5
        (-53.113, 0.9, (1.59522, 67.7)),
        (25.16, 0.3, None),
        (20.13, 3.28, (1.85478, 24.8)),
        (106.753, d9, None),
        (INF, 2.2, None),  # 10: stop
        (725.432, 1.38, (1.64, 60.1)),
        (-44.098, d12, None),
        (-41.409, 0.8, (1.804, 46.6)),
        (-485.697, d14, None),
        (16.936, 2.38, (1.755, 52.3)),  # 15
        (50.548, 0.2, None),
        (18.924, 0.8, (1.8919, 37.1)),
        (12.345, 3.31, (1.6516, 58.5)),
        (87.608, 1.25, None),
        (123.604, 0.75, (1.8515, 40.8)),  # 20
        (9.666, 4.16, (1.58313, 59.4)),
        (-103.215, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11073684B2/data-5")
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
